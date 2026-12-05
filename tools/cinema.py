"""Cinematics: scenes the server stages for one player at a time (mod-dnd DndCinema.cpp, addon DnDCinema.lua).

A scene is a cast and a list of beats in time order. Write one with Scene (Razorman Christmas's prologue is
tools/rm_prologue.py); make_world_sql writes every scene of the campaign into dnd_cinema / dnd_cinema_actor /
dnd_cinema_beat (2026_12_05_00_dnd_cinema.sql, in each campaign's tree: the main campaign has none yet).

How it plays, and so how to write it:
  - The camera is a marker the player's view is bound to. The client hangs its camera behind the marker and looks AT
    it, so a shot is written as where the eye is and what it looks at: cam(eye=(x, y), at=(x, y, lift), ...) puts the
    marker on `at` (lift metres over the ground), facing away from the eye, and sets the zoom to the eye's distance
    (the addon: DnDCinema.lua). The client picks the pitch (a little from above), and pulls the camera in where a
    hill is behind it. `glide` (seconds) eases it there from the last shot, dolly and turn at once; 0 is a cut.
  - Heights: x, y are written; z comes from the client's own terrain (tools/adt.py), cached in
    tools/cinema_ground.json so building SQL needs no MPQs. The server snaps an actor to its own ground (a floor, a
    bridge) within a few metres of that.
  - The cast are summons only the viewer sees, in a phase of their own (the world's people and other players are out of
    the picture) until "present", which brings the world back into view with the cast beside it.
  - Beats run in time order, those at the same time in the order written. Every scene opens with a shot at 0 and
    closes with end() (the last beat).

LOOKS: creature displays of our own the client patch adds (tools/make_patch.py build_creature_looks): stock world models
worn by a creature, so the cast can carry a Winter Veil tree off on a sledge. The server reads the same DBCs.
"""
import json
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
GROUND_CACHE = HERE / "cinema_ground.json"

CAST_ENTRY = 9103001            # the body every actor wears: nameless, harmless (its display is set per actor)
INVISIBLE = 11686
PITCH = math.radians(20)        # roughly the client's own, for checking where an eye ends up

# creature displays made from world models (display id: (model id, GameObjectDisplayInfo id it takes the model of,
# what it is)); the models are cloned from a stock creature tree's (CreatureModelData 2297) so the rest is sane
LOOKS = {
    32801: (3501, 5371, "the Horde's smaller Winter Veil tree"),
    32802: (3502, 5252, "the Horde's great Winter Veil tree"),
    32803: (3503, 5254, "a wrapped present (1)"),
    32804: (3504, 5255, "a wrapped present (2)"),
    32805: (3505, 5256, "a wrapped present (3)"),
    32806: (3506, 5257, "a wrapped present (4)"),
    32807: (3507, 5258, "a wrapped present (5)"),
    32808: (3508, 5259, "a wrapped present (6)"),
    32809: (3509, 6540, "a standing Horde lantern"),
}

# emotes, stand states, weather (SharedDefines.h, UnitDefines.h, Weather.h)
TALK, WAVE, CHEER, EXCLAIM, QUESTION, LAUGH, RUDE, ROAR, KNEEL_ONCE, CRY, BEG, SHOUT, FLEX, POINT = \
    1, 3, 4, 5, 6, 11, 14, 15, 16, 18, 20, 22, 23, 25
WOUND, WOUND_HARD, ATTACK1H, ATTACK2H, BATTLE_ROAR, KICK, SALUTE, YES, NO, LOOT, STOMP = \
    33, 34, 36, 37, 53, 60, 66, 273, 274, 381, 388
STATE_NONE, STATE_SLEEP, STATE_STUN, STATE_WORK, STATE_READY1H, STATE_COWER, STATE_LAUGH = 0, 12, 64, 173, 333, 431, 392
STAND, SIT, SLEEP, DEAD, KNEEL = 0, 1, 3, 7, 8
FINE, LIGHT_SNOW, MEDIUM_SNOW, HEAVY_SNOW = 0, 6, 7, 8

KINDS = {"cam", "place", "walk", "run", "face", "emote", "state", "stand", "say", "title", "fadeout", "fadein", "music",
         "sound", "follow", "stop", "hide", "scale", "display", "mount", "weapon", "npcemote", "night", "weather",
         "present", "end"}
MAX_LINE = 200                  # an addon message carries ~250 bytes, its header included


class _Ground:
    """terrain heights, from the cache or (when a mark is new) the client's map tiles"""
    def __init__(self):
        self.cache = json.loads(GROUND_CACHE.read_text()) if GROUND_CACHE.exists() else {}
        self.dirty = False
        self._tiles = {}
        self._chain = None

    def __call__(self, mapname, x, y):
        key = f"{mapname}:{x:.1f},{y:.1f}"
        if key not in self.cache:
            import adt
            import mpq
            if self._chain is None:
                self._chain = mpq.Chain()
            t = adt.tile_of(x, y)
            if (mapname, t) not in self._tiles:
                self._tiles[(mapname, t)] = adt.Adt(self._chain.read(adt.tile_name(mapname, *t)), *t)
            h = self._tiles[(mapname, t)].height(x, y)
            assert h is not None, f"no ground at {x}, {y}"
            self.cache[key] = round(h, 2)
            self.dirty = True
        return self.cache[key]

    def save(self):
        if self.dirty:
            GROUND_CACHE.write_text(json.dumps(self.cache, indent=0, sort_keys=True) + "\n", newline="\n")
            self.dirty = False


GROUND = _Ground()


class Actor:
    def __init__(self, scene, aid, name, display, at, scale, mount, weapons, stand, state, shown):
        self.scene, self.id, self.name = scene, aid, name
        self.display, self.scale, self.mount, self.weapons = display, scale, mount, (list(weapons) + [0, 0, 0])[:3]
        self.x, self.y, self.o = at[0], at[1], at[2] if len(at) > 2 else 0.0
        self.stand, self.state, self.shown = stand, state, shown


class Scene:
    def __init__(self, sid, name, trigger="", mapname="Kalimdor", map_id=1):
        self.id, self.name, self.trigger, self.mapname, self.map = sid, name, trigger, mapname, map_id
        self.cast = []
        self.beats = []              # (at ms, actor id, kind, x, y, z, o, num, arg, text)
        self.t = 0.0
        self._cam_at = None          # the last shot's marker (for the staging check)

    # ------------------------------------------------------------------ the cast
    def actor(self, name, display, at, scale=1.0, mount=0, weapons=(), stand=STAND, state=STATE_NONE, shown=True):
        a = Actor(self, len(self.cast) + 1, name, display, at, scale, mount, weapons, stand, state, shown)
        assert a.id < 256
        self.cast.append(a)
        return a

    # ------------------------------------------------------------------ time
    def at(self, seconds):
        """the time the next beats happen at; a shot's beats can be written together and run past the next shot's
        start (beats are put in time order when the scene is built, those at the same time in the order written)"""
        assert seconds >= 0
        self.t = seconds
        return self

    def _beat(self, kind, actor=None, x=0.0, y=0.0, z=0.0, o=0.0, num=0.0, arg=0, text=""):
        assert kind in KINDS, kind
        assert len(text) <= 255
        self.beats.append((int(round(self.t * 1000)), actor.id if actor else 0, kind, x, y, z, o, num, int(arg), text))

    def _z(self, x, y):
        return GROUND(self.mapname, x, y)

    # ------------------------------------------------------------------ the camera
    def cam(self, eye, at, lift=1.6, glide=0.0):
        """a shot: the eye (x, y) looks at `at` (x, y), `lift` metres above the ground there; glide seconds to get
        there from the last shot (0: a cut)"""
        ax, ay = at[0], at[1]
        dx, dy = ax - eye[0], ay - eye[1]
        dist = math.hypot(dx, dy)
        assert 2.0 <= dist <= 40.0, f"{self.name} at {self.t}s: the eye is {dist:.1f} m from what it looks at (2-40)"
        heading = math.atan2(dy, dx) % (2 * math.pi)
        z = self._z(ax, ay) + lift
        self._beat("cam", None, ax, ay, round(z, 2), round(heading, 4), round(dist, 1), int(glide * 1000))

    # ------------------------------------------------------------------ the cast at work
    def place(self, a, x, y, o=None):
        self._beat("place", a, x, y, self._z(x, y), a.o if o is None else o)

    def walk(self, a, x, y, speed=0.0):
        self._beat("walk", a, x, y, self._z(x, y), 0.0, speed)

    def run(self, a, x, y, speed=0.0):
        self._beat("run", a, x, y, self._z(x, y), 0.0, speed)

    def face(self, a, o=None, toward=None):
        if toward is not None:
            self._beat("face", a, arg=toward.id)
        else:
            self._beat("face", a, o=o)

    def face_point(self, a, x, y, frm):
        """face (x, y) from where the actor will be (frm: its x, y)"""
        self._beat("face", a, o=math.atan2(y - frm[1], x - frm[0]) % (2 * math.pi))

    def emote(self, a, e):
        self._beat("emote", a, arg=e)

    def state(self, a, s):
        self._beat("state", a, arg=s)

    def stand(self, a, s):
        self._beat("stand", a, arg=s)

    def follow(self, a, leader, dist=2.0, angle=math.pi):
        self._beat("follow", a, o=angle, num=dist, arg=leader.id)

    def stop(self, a):
        self._beat("stop", a)

    def hide(self, a, seen=False):
        """the actor leaves the scene; seen: in the picture, on purpose (a present picked up under a looter's hands)"""
        self._beat("hide", a, arg=1 if seen else 0)

    def scale(self, a, s):
        self._beat("scale", a, num=s)

    def mount(self, a, display):
        self._beat("mount", a, arg=display)

    # ------------------------------------------------------------------ words, sound and the screen
    def say(self, a, speaker, line, emote=TALK):
        """a line, with its speaker's name; `a` (an actor, or None) talks while it's said (emote -1: no gesture)"""
        assert len(line) + len(speaker) <= MAX_LINE, f"a line of at most {MAX_LINE} characters: {line[:40]}..."
        assert "|" not in speaker and "^" not in line + speaker
        self._beat("say", a, arg=emote, text=f"{speaker}|{line}")

    def narrate(self, line):
        self.say(None, "", line, emote=-1)

    def title(self, text, seconds=4.0):
        assert "^" not in text
        self._beat("title", None, arg=int(seconds * 1000), text=text)

    def fadeout(self, seconds=1.0):
        self._beat("fadeout", None, arg=int(seconds * 1000))

    def fadein(self, seconds=1.0):
        self._beat("fadein", None, arg=int(seconds * 1000))

    def music(self, sound_id):
        self._beat("music", None, arg=sound_id)

    def sound(self, sound_id, a=None):
        self._beat("sound", a, arg=sound_id)

    def night(self, hour):
        self._beat("night", None, arg=hour)

    def weather(self, state, grade=0.5):
        self._beat("weather", None, num=grade, arg=state)

    def present(self, facing):
        """back to now: the world in view again (its people, other players), the viewer's hero back, facing so"""
        self._beat("present", None, o=facing)

    def npcemote(self, entry, e):
        """someone of the present-day world (after present()), the nearest of that entry to the viewer"""
        self._beat("npcemote", None, num=float(entry), arg=e)

    def end(self):
        self._beat("end")

    # ------------------------------------------------------------------ checks and SQL
    def check(self):
        self.beats.sort(key=lambda b: b[0])          # (stable: beats at the same time keep the order written)
        assert self.beats and self.beats[0][0] == 0 and self.beats[0][2] == "cam", \
            f"{self.name}: a scene opens with a shot at 0"
        assert self.beats[-1][2] == "end", f"{self.name}: a scene closes with end()"
        ids = {a.id for a in self.cast}
        for b in self.beats:
            assert b[1] == 0 or b[1] in ids, f"{self.name}: beat {b} has no such actor"
            if b[2] in ("follow", "face") and b[8]:
                assert b[8] in ids, f"{self.name}: beat {b} follows / faces no such actor"
        # turning an actor (or sitting it down) while it still walks stops it where it is (the server's facing
        # replaces its path): a walk has to be over first. (Its length: straight there, and a tenth for the path.)
        pos = {a.id: (a.x, a.y) for a in self.cast}
        busy = {}                                    # actor: (walking until ms, the beat that set it off)
        early = []
        for b in self.beats:
            t, actor, kind = b[0], b[1], b[2]
            if not actor:
                continue
            if kind in ("walk", "run"):
                speed = b[7] or (2.5 if kind == "walk" else 7.0)
                dist = math.hypot(b[3] - pos[actor][0], b[4] - pos[actor][1])
                busy[actor] = (t + int(dist * 1.1 / speed * 1000), b)
                pos[actor] = (b[3], b[4])
            elif kind == "place":
                busy.pop(actor, None)
                pos[actor] = (b[3], b[4])
            elif kind in ("follow", "stop", "hide"):
                busy.pop(actor, None)
            elif kind in ("face", "stand", "emote") and actor in busy and t < busy[actor][0]:
                name = next(a.name for a in self.cast if a.id == actor)
                early.append(f"{name}: {kind} at {t / 1000:.1f}s, still on the {busy[actor][1][2]} from "
                             f"{busy[actor][1][0] / 1000:.1f}s until {busy[actor][0] / 1000:.1f}s")
        problems = [f"turned mid-walk: {e}" for e in early] + [f"on camera: {p}" for p in self.continuity()]
        assert not problems, f"{self.name}:\n  " + "\n  ".join(problems)
        return True

    # roughly what the client's camera takes in: this far either side of where it looks, this far out
    HALF_VIEW = math.radians(42)
    VIEW_RANGE = 70.0

    def continuity(self):
        """an actor appearing, vanishing or jumping somewhere in the middle of a shot, where it can be seen: a place /
        hide is meant for a cut (the same moment as a shot's cut) or for somewhere out of the picture"""
        shown = {a.id: a.shown for a in self.cast}
        moves = {a.id: (0, (a.x, a.y), (a.x, a.y), 0) for a in self.cast}    # (start ms, from, to, end ms)
        cams = []                                    # (ms, x, y, o, num, glide ms)
        cuts = set()
        out = []

        def where(actor, t):
            t0, p0, p1, t1 = moves[actor]
            u = 1.0 if t1 <= t0 or t >= t1 else max(0.0, (t - t0) / (t1 - t0))
            return p0[0] + (p1[0] - p0[0]) * u, p0[1] + (p1[1] - p0[1]) * u

        def camera(t):
            # the shot at t: its marker, gliding from the shot before (straight there, as DndCinema.cpp's steps go)
            cur = None
            for i, c in enumerate(cams):
                if c[0] > t:
                    break
                cur = i
            if cur is None:
                return None
            ms, x, y, o, num, glide = cams[cur]
            if glide and cur > 0 and t < ms + glide:
                _, px, py, po, pn, _ = cams[cur - 1]
                u = (t - ms) / glide
                turn = math.remainder(o - po, 2 * math.pi)
                return px + (x - px) * u, py + (y - py) * u, po + turn * u, pn + (num - pn) * u
            return x, y, o, num

        def seen(t, x, y):
            c = camera(t)
            if not c:
                return False
            mx, my, o, num = c
            ex, ey = mx - num * math.cos(o), my - num * math.sin(o)
            dx, dy = x - ex, y - ey
            d = math.hypot(dx, dy)
            return 0.5 < d < self.VIEW_RANGE and abs(math.remainder(math.atan2(dy, dx) - o, 2 * math.pi)) < self.HALF_VIEW

        for b in self.beats:
            if b[2] == "cam":
                cams.append((b[0], b[3], b[4], b[6], b[7], b[8]))
                if not b[8]:
                    cuts.add(b[0])
        for b in self.beats:
            t, actor, kind = b[0], b[1], b[2]
            if not actor:
                continue
            name = next(a.name for a in self.cast if a.id == actor)
            if kind in ("walk", "run"):
                speed = b[7] or (2.5 if kind == "walk" else 7.0)
                p0 = where(actor, t)
                moves[actor] = (t, p0, (b[3], b[4]), t + int(math.hypot(b[3] - p0[0], b[4] - p0[1]) / speed * 1000))
            elif kind in ("place", "hide"):
                at_cut = t in cuts
                before = where(actor, t)
                if kind == "place":
                    if not at_cut and shown[actor] and seen(t, *before):
                        out.append(f"{name} jumps away at {t / 1000:.1f}s, from {before[0]:.0f},{before[1]:.0f} in the picture")
                    if not at_cut and seen(t, b[3], b[4]):
                        out.append(f"{name} {'jumps' if shown[actor] else 'appears'} at {t / 1000:.1f}s, at "
                                   f"{b[3]:.0f},{b[4]:.0f} in the picture")
                    moves[actor] = (t, (b[3], b[4]), (b[3], b[4]), t)
                    shown[actor] = True
                else:
                    if not at_cut and not b[8] and shown[actor] and seen(t, *before):
                        out.append(f"{name} vanishes at {t / 1000:.1f}s, at {before[0]:.0f},{before[1]:.0f} in the picture")
                    shown[actor] = False
            elif kind in ("follow", "stop"):
                p = where(actor, t)
                moves[actor] = (t, p, p, t)          # (a follower: wherever its leader goes - not tracked)
        return out

    def sql_rows(self):
        self.check()
        cast = []
        for a in self.cast:
            z = self._z(a.x, a.y)
            cast.append(f"({self.id}, {a.id}, '{_q(a.name)}', {a.display}, {a.scale}, {a.mount}, {a.weapons[0]}, "
                        f"{a.weapons[1]}, {a.weapons[2]}, {a.x}, {a.y}, {z}, {round(a.o, 4)}, {a.stand}, {a.state}, "
                        f"{1 if a.shown else 0})")
        beats = [f"({self.id}, {i}, {b[0]}, {b[1]}, '{b[2]}', {round(b[3], 2)}, {round(b[4], 2)}, {round(b[5], 2)}, "
                 f"{round(b[6], 4)}, {round(b[7], 2)}, {b[8]}, '{_q(b[9])}')" for i, b in enumerate(self.beats)]
        return cast, beats

    def length(self):
        return self.beats[-1][0] / 1000.0


def _q(s):
    return s.replace("\\", "\\\\").replace("'", "\\'")


def sql(scenes):
    """the cinematic tables, the cast's body, and every scene's rows"""
    rows_c, rows_a, rows_b = [], [], []
    for sc in scenes:
        rows_c.append(f"({sc.id}, '{_q(sc.name)}', '{sc.trigger}', {sc.map})")
        cast, beats = sc.sql_rows()
        rows_a += cast
        rows_b += beats
    GROUND.save()
    sep = ",\n"
    out = f"""-- mod-dnd cinematics (generated by tools/make_world_sql.py from tools/cinema.py and the campaign's scenes)
-- the body every actor wears: nameless, harmless, unselectable (DndCinema.cpp sets its look per actor)
DELETE FROM `creature_template` WHERE `entry` = {CAST_ENTRY};
DELETE FROM `creature_template_model` WHERE `CreatureID` = {CAST_ENTRY};
DELETE FROM `creature_equip_template` WHERE `CreatureID` = {CAST_ENTRY};
CREATE TEMPORARY TABLE `dnd_tmp_ct` SELECT * FROM `creature_template` WHERE `entry` = 3296;
UPDATE `dnd_tmp_ct` SET `entry` = {CAST_ENTRY}, `name` = '', `subname` = NULL, `faction` = 35, `npcflag` = 0,
  `gossip_menu_id` = 0, `minlevel` = 1, `maxlevel` = 1, `AIName` = '', `ScriptName` = '', `RegenHealth` = 0,
  `MovementType` = 0, `lootid` = 0, `mingold` = 0, `maxgold` = 0, `unit_flags` = 0x02000302;
INSERT INTO `creature_template` SELECT * FROM `dnd_tmp_ct`;
DROP TEMPORARY TABLE `dnd_tmp_ct`;
INSERT INTO `creature_template_model` (`CreatureID`, `Idx`, `CreatureDisplayID`, `DisplayScale`, `Probability`, `VerifiedBuild`)
  VALUES ({CAST_ENTRY}, 0, {INVISIBLE}, 1, 1, 0);
DELETE FROM `creature_template_addon` WHERE `entry` = {CAST_ENTRY};

DROP TABLE IF EXISTS `dnd_cinema`;
CREATE TABLE `dnd_cinema` (
  `id` INT UNSIGNED NOT NULL,
  `name` VARCHAR(64) NOT NULL,
  `trigger` VARCHAR(16) NOT NULL DEFAULT '',
  `map` INT UNSIGNED NOT NULL DEFAULT 0,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
DROP TABLE IF EXISTS `dnd_cinema_actor`;
CREATE TABLE `dnd_cinema_actor` (
  `cinema` INT UNSIGNED NOT NULL,
  `actor` TINYINT UNSIGNED NOT NULL,
  `name` VARCHAR(64) NOT NULL DEFAULT '',
  `display` INT UNSIGNED NOT NULL DEFAULT 0,
  `scale` FLOAT NOT NULL DEFAULT 1,
  `mount` INT UNSIGNED NOT NULL DEFAULT 0,
  `weapon1` INT UNSIGNED NOT NULL DEFAULT 0,
  `weapon2` INT UNSIGNED NOT NULL DEFAULT 0,
  `weapon3` INT UNSIGNED NOT NULL DEFAULT 0,
  `x` FLOAT NOT NULL, `y` FLOAT NOT NULL, `z` FLOAT NOT NULL, `o` FLOAT NOT NULL DEFAULT 0,
  `stand` TINYINT UNSIGNED NOT NULL DEFAULT 0,
  `emote_state` INT UNSIGNED NOT NULL DEFAULT 0,
  `shown` TINYINT UNSIGNED NOT NULL DEFAULT 1,
  PRIMARY KEY (`cinema`, `actor`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
DROP TABLE IF EXISTS `dnd_cinema_beat`;
CREATE TABLE `dnd_cinema_beat` (
  `cinema` INT UNSIGNED NOT NULL,
  `seq` INT UNSIGNED NOT NULL,
  `at_ms` INT UNSIGNED NOT NULL,
  `actor` TINYINT UNSIGNED NOT NULL DEFAULT 0,
  `kind` VARCHAR(12) NOT NULL,
  `x` FLOAT NOT NULL DEFAULT 0, `y` FLOAT NOT NULL DEFAULT 0, `z` FLOAT NOT NULL DEFAULT 0, `o` FLOAT NOT NULL DEFAULT 0,
  `num` FLOAT NOT NULL DEFAULT 0,
  `arg` INT NOT NULL DEFAULT 0,
  `text` VARCHAR(255) NOT NULL DEFAULT '',
  PRIMARY KEY (`cinema`, `seq`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4;
"""
    if rows_c:
        out += f"""INSERT INTO `dnd_cinema` (`id`, `name`, `trigger`, `map`) VALUES
{sep.join(rows_c)};
INSERT INTO `dnd_cinema_actor` (`cinema`, `actor`, `name`, `display`, `scale`, `mount`, `weapon1`, `weapon2`, `weapon3`,
  `x`, `y`, `z`, `o`, `stand`, `emote_state`, `shown`) VALUES
{sep.join(rows_a)};
INSERT INTO `dnd_cinema_beat` (`cinema`, `seq`, `at_ms`, `actor`, `kind`, `x`, `y`, `z`, `o`, `num`, `arg`, `text`) VALUES
{sep.join(rows_b)};
"""
    return out


def campaign_scenes():
    """the scenes of the campaign being built (tools/campaign.py)"""
    import campaign
    if campaign.RAZORMAN:
        import rm_prologue
        return [rm_prologue.SCENE]
    return []


def script(scene):
    """the scene as a screenplay (for reading it through): py tools/cinema.py [--campaign razorman]"""
    lines = [f"{scene.name} ({scene.length():.0f} s)"]
    names = {a.id: a.name for a in scene.cast}
    for at, aid, kind, *_rest, arg, text in scene.beats:
        if kind == "say":
            who, line = text.split("|", 1)
            lines.append(f"{at / 1000:6.1f}  {(who or 'NARRATOR').upper()}: {line}")
        elif kind == "title":
            lines.append(f"{at / 1000:6.1f}  [TITLE] {text}")
        elif kind == "cam":
            lines.append(f"{at / 1000:6.1f}  -- shot" + (f" (glide {arg / 1000:.1f} s)" if arg else " (cut)"))
        elif kind in ("present", "fadeout", "fadein", "music", "end"):
            lines.append(f"{at / 1000:6.1f}  [{kind}{' ' + str(arg) if kind == 'music' else ''}]")
    return "\n".join(lines)


if __name__ == "__main__":
    for sc in campaign_scenes():
        sc.check()
        print(script(sc))
        GROUND.save()
