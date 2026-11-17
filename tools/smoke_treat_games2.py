"""The second set of minigames (addon/DnD/DnDGames2.lua) for tools/smoke_treat_games.py: how to win each one, and
how to lose each puzzle. Each player reads DnDGame_State (what the game exposes for this) and clicks like a player."""


def pry(L):
    L.execute('''
      Tick(0.2)
      for _, n in ipairs(DnDGame_State.nails) do
        Click(n.x, n.y)
        for i = 1, 30 do Move(n.x, n.y + 4 * i) Tick(0.02) end
        Up() Tick(0.1)
      end
    ''')


def pan(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      Click(s.cx + 60, s.cy)
      for i = 1, 600 do
        if Done() then break end
        local a = i * 0.15
        Move(s.cx + 60 * math.cos(a), s.cy + 60 * math.sin(a)) Tick(0.02)
      end
      Up()
    ''')


def sift(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      Click(s.cx, s.cy)
      for i = 1, 400 do
        if Done() then break end
        local side = (math.floor(i / 4) % 2 == 0) and 1 or -1
        Move(s.cx + side * 30 + (i % 4) * side * 5, s.cy) Tick(0.02)
      end
      Up()
    ''')


def shards(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      for round = 1, 60 do
        local any = false
        for _, p in ipairs(s.pieces) do
          if not p.set then
            any = true
            local x, y = s.hx + p.dx + p.mx, s.hy + p.dy + p.my
            Click(x, y) Tick(0.02)
            Move(x - p.dx, y - p.dy) Tick(0.02)
            Up() Tick(0.02)
          end
        end
        if not any then break end
      end
    ''')


def dial_win(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      for step = 1, #s.combo do
        local guard = 0
        while (s.pos() ~= s.combo[step] or guard == 0) and guard < 45 do Wheel(s.dir[step]) Tick(0.02) guard = guard + 1 end
        Click(s.hx, s.hy) Tick(0.1)
      end
    ''')


def dial_lose(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      for i = 1, 3 do
        if s.pos() == s.combo[s.step()] then Wheel(1) end
        Click(s.hx, s.hy) Tick(0.3)
      end
    ''')


def slide_win(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      local tr = s.trail
      for k = #tr - 1, 1, -1 do
        local x, y = s.Pos(tr[k])
        Click(x, y) Tick(0.15)
      end
    ''')


def slide_lose(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      local tr = s.trail
      for i = 1, 100 do
        if Done() then break end
        -- step one tile back toward home and straight out again
        local x, y = s.Pos(tr[#tr - 1])
        Click(x, y) Tick(0.05)
        x, y = s.Pos(tr[#tr])
        Click(x, y) Tick(0.05)
      end
    ''')


def pipes_win(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      local N, E, S, W = 1, 2, 4, 8
      local function DirTo(a, b)
        if b[1] > a[1] then return E elseif b[1] < a[1] then return W elseif b[2] > a[2] then return S else return N end
      end
      local function Opp(d) return d == N and S or d == S and N or d == E and W or E end
      for i, p in ipairs(s.path) do
        if Done() then break end
        local into = i == 1 and W or Opp(DirTo(s.path[i - 1], p))
        local out = i == #s.path and E or DirTo(p, s.path[i + 1])
        local cl = s.cells[p[1]][p[2]]
        local guard = 0
        while s.RotMask(s.BASE[cl.kind], cl.q) ~= into + out and guard < 4 and not Done() do
          local x, y = s.Pos(p[1], p[2])
          Click(x, y) Tick(0.03)
          guard = guard + 1
        end
      end
    ''')


def pipes_lose(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      local onPath = {}
      for _, p in ipairs(s.path) do onPath[p[1] * 10 + p[2]] = true end
      local tc, tr = s.path[1][1], s.path[1][2]
      for c = 1, s.cols do for r = 1, s.rows do if not onPath[c * 10 + r] then tc, tr = c, r end end end
      for i = 1, 60 do
        if Done() then break end
        local x, y = s.Pos(tc, tr)
        Click(x, y) Tick(0.03)
      end
    ''')


def wards_win(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      for _, i in ipairs(s.picked) do
        local t = s.tiles[i]
        Click(t.x, t.y) Tick(0.05)
      end
    ''')


def wards_lose(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      local t = s.tiles[1]
      for i = 1, 30 do if Done() then break end Click(t.x, t.y) Tick(0.05) end
    ''')


def pairs_win(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      local done = {}
      for i, a in ipairs(s.tiles) do
        if not done[i] then
          for j = i + 1, #s.tiles do
            if not done[j] and s.tiles[j].kind == a.kind then
              done[i], done[j] = true, true
              Click(a.x, a.y) Tick(0.05)
              Click(s.tiles[j].x, s.tiles[j].y) Tick(0.1)
              break
            end
          end
        end
      end
    ''')


def pairs_lose(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      local a = s.tiles[1]
      local b
      for j = 2, #s.tiles do if s.tiles[j].kind ~= a.kind then b = s.tiles[j] break end end
      for i = 1, 12 do if Done() then break end Click(a.x, a.y) Tick(0.05) Click(b.x, b.y) Tick(1) end
    ''')


def sticks_win(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      for round = 1, 40 do
        if Done() then break end
        for _, b in ipairs(s.beams) do
          if not b.gone and not s.Pinned(b) then
            -- a point on it that no beam above lies near
            for k = 1, 9 do
              local t = k / 10
              local x, y = b.x1 + (b.x2 - b.x1) * t, b.y1 + (b.y2 - b.y1) * t
              local clear = true
              for _, o in ipairs(s.beams) do
                if not o.gone and o.z > b.z then
                  local dx, dy = o.x2 - o.x1, o.y2 - o.y1
                  local u = math.max(0, math.min(1, ((x - o.x1) * dx + (y - o.y1) * dy) / (dx * dx + dy * dy)))
                  if math.sqrt((x - o.x1 - dx * u) ^ 2 + (y - o.y1 - dy * u) ^ 2) < 11 then clear = false end
                end
              end
              if clear then Click(x, y) Tick(0.05) break end
            end
            break
          end
        end
      end
    ''')


def sticks_lose(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      for round = 1, 10 do
        if Done() then break end
        local hit = false
        for _, b in ipairs(s.beams) do
          if not hit and not b.gone and s.Pinned(b) then
            for k = 1, 9 do
              local t = k / 10
              local x, y = b.x1 + (b.x2 - b.x1) * t, b.y1 + (b.y2 - b.y1) * t
              local clear = true
              for _, o in ipairs(s.beams) do
                if not o.gone and o.z > b.z then
                  local dx, dy = o.x2 - o.x1, o.y2 - o.y1
                  local u = math.max(0, math.min(1, ((x - o.x1) * dx + (y - o.y1) * dy) / (dx * dx + dy * dy)))
                  if math.sqrt((x - o.x1 - dx * u) ^ 2 + (y - o.y1 - dy * u) ^ 2) < 11 then clear = false end
                end
              end
              if clear then Click(x, y) Tick(0.4) hit = true break end
            end
          end
        end
        if not hit then break end
      end
    ''')


def wire_win(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      local p = s.pts
      Click(p[1][1], p[1][2]) Tick(0.02)
      for i = 1, #p - 1 do
        for k = 1, 20 do
          local t = k / 20
          Move(p[i][1] + (p[i + 1][1] - p[i][1]) * t, p[i][2] + (p[i + 1][2] - p[i][2]) * t) Tick(0.02)
        end
      end
    ''')


def wire_lose(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      local p = s.pts
      for i = 1, 3 do
        if Done() then break end
        Click(p[1][1], p[1][2]) Tick(0.02)
        Move(p[1][1] + 10, p[1][2] + 60) Tick(0.05)
        Up() Tick(0.4)
      end
    ''')


def pour_win(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      for _, v in ipairs(s.vials) do
        Click(v.x, (s.top + s.bottom) / 2)
        for i = 1, 500 do
          Tick(0.02)
          if v.level + s.rate * s.lag >= v.mark then break end
        end
        Up() Tick(0.6)
      end
    ''')


def pour_lose(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      local v = s.vials[1]
      for i = 1, 4 do
        if Done() then break end
        Click(v.x, (s.top + s.bottom) / 2)
        for k = 1, 300 do Tick(0.02) if s.active() == nil or Done() then break end end
        Up() Tick(0.2)
      end
    ''')


def fish_win(L):
    L.execute('''
      Tick(0.1)
      local s = DnDGame_State
      local down = false
      for i = 1, 6000 do
        if Done() then break end
        local want = s.tension() < (s.lo + s.hi) / 2
        if want and not down then Click(200, 150) down = true elseif not want and down then Up() down = false end
        Tick(0.02)
      end
      if down then Up() end
    ''')


def fish_lose(L):
    L.execute('''
      Tick(0.1)
      for i = 1, 4 do
        if Done() then break end
        Click(200, 150)
        for k = 1, 400 do Tick(0.02) if Done() then break end end
        Up() Tick(0.1)
      end
    ''')


def cipher_win(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      local w, ring, n = s.wheels, s.ring, #s.wheels
      -- presses: press[i] turns every wheel in Linked(i). Chase from the left, trying each count for the first
      local best
      for x = 0, ring - 1 do
        local pos = {}
        for i = 1, n do pos[i] = w[i].pos end
        local press = {}
        local function Do(i, k) press[i] = (press[i] or 0) + k for _, j in ipairs(s.Linked(i)) do if pos[j] then pos[j] = (pos[j] + k) % ring end end end
        local first = 1
        if #s.Linked(1) == 2 and s.Linked(1)[1] == 0 then first = 1 end
        local hard = #s.Linked(2) == 3
        if hard then
          Do(1, x)
          for i = 2, n do Do(i, (w[i - 1].want - pos[i - 1]) % ring) end
        else
          if x > 0 then break end
          for i = 1, n do Do(i, (w[i].want - pos[i]) % ring) end
        end
        local ok = true
        for i = 1, n do if pos[i] ~= w[i].want then ok = false end end
        if ok then
          local cost = 0
          for i = 1, n do local k = (press[i] or 0) % ring cost = cost + math.min(k, ring - k) end
          if not best or cost < best.cost then best = { cost = cost, press = press } end
        end
      end
      for i = 1, n do
        local k = (best.press[i] or 0) % ring
        local x = s.ox + (i - 0.5) * s.cw
        if k <= ring / 2 then
          for _ = 1, k do Click(x, 150 + 40) Tick(0.03) end
        else
          for _ = 1, ring - k do Click(x, 150 - 20) Tick(0.03) end
        end
      end
    ''')


def cipher_lose(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      local x = s.ox + 0.5 * s.cw
      for i = 1, 40 do
        if Done() then break end
        Click(x, 150 + 40) Tick(0.03) Click(x, 150 - 20) Tick(0.03)
      end
    ''')


def tracks_win(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      for step = 1, 12 do
        if Done() then break end
        local n = s.next()
        if n then Click(n.x, n.y) Tick(0.1) end
      end
    ''')


def tracks_lose(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      for i = 1, 5 do
        if Done() then break end
        local n = s.next()
        for _, p in ipairs(s.prints()) do
          if p.trail ~= "quarry" and (p.x - n.x) ^ 2 + (p.y - n.y) ^ 2 > 30 * 30 then Click(p.x, p.y) Tick(0.2) break end
        end
      end
    ''')


def shells_win(L):
    L.execute('''
      local s = DnDGame_State
      for i = 1, 600 do Tick(0.02) if s.phase() == "guess" then break end end
      Click(s.X(s.prizeSlot()), 150) Tick(0.1)
    ''')


def shells_lose(L):
    L.execute('''
      local s = DnDGame_State
      for round = 1, 3 do
        for i = 1, 700 do Tick(0.02) if s.phase() == "guess" or Done() then break end end
        if Done() then break end
        local wrong = s.prizeSlot() % #s.cups + 1
        Click(s.X(wrong), 150) Tick(0.1)
      end
    ''')


def forge_win(L):
    L.execute('''
      Tick(0.1)
      local s = DnDGame_State
      for i = 1, 3000 do
        if Done() then break end
        if s.heat() < (s.lo + s.hi) / 2 - 0.04 then Click(s.bx, s.by) Up() end
        Tick(0.05)
      end
    ''')


def forge_lose(L):
    L.execute('''
      Tick(0.1)
      local s = DnDGame_State
      for i = 1, 600 do
        if Done() then break end
        Click(s.bx, s.by) Up() Tick(0.1)
      end
    ''')


NEW_GAMES = tuple(
    [("pry", "pry", 0, pry, "1"), ("pry hard", "pry", 1, pry, "1"), ("pan", "pan", 0, pan, "1"),
     ("sift", "sift", 0, sift, "1"), ("shards", "shards", 0, shards, "1")]
    + [(f"{k} win {'hard' if lv else 'easy'}", k, lv, win, "1") for k, win, _ in (
        ("dial", dial_win, dial_lose), ("slide", slide_win, slide_lose), ("pipes", pipes_win, pipes_lose),
        ("wards", wards_win, wards_lose), ("pairs", pairs_win, pairs_lose), ("sticks", sticks_win, sticks_lose),
        ("wire", wire_win, wire_lose), ("pour", pour_win, pour_lose), ("fish", fish_win, fish_lose),
        ("cipher", cipher_win, cipher_lose), ("tracks", tracks_win, tracks_lose), ("shells", shells_win, shells_lose),
        ("forge", forge_win, forge_lose)) for lv in (0, 1)]
    + [(f"{k} lose", k, 1, lose, "0") for k, _, lose in (
        ("dial", dial_win, dial_lose), ("slide", slide_win, slide_lose), ("pipes", pipes_win, pipes_lose),
        ("wards", wards_win, wards_lose), ("pairs", pairs_win, pairs_lose), ("sticks", sticks_win, sticks_lose),
        ("wire", wire_win, wire_lose), ("pour", pour_win, pour_lose), ("fish", fish_win, fish_lose),
        ("cipher", cipher_win, cipher_lose), ("tracks", tracks_win, tracks_lose), ("shells", shells_win, shells_lose),
        ("forge", forge_win, forge_lose))])
