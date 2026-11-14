"""The third set of minigames (addon/DnD/DnDGames3.lua) for tools/smoke_treat_games.py: a player that wins each one
and, for the puzzles, one that loses. They read DnDGame_State and click like a player would."""


def mirror_win(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      for c = 1, s.cols do for r = 1, s.rows do
        local g = s.grid[c][r]
        if g and g.want and g.m ~= g.want and not Done() then local x, y = s.Pos(c, r) Click(x, y) Tick(0.05) end
      end end
    ''')


def mirror_lose(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      local dx, dy
      for c = 1, s.cols do for r = 1, s.rows do
        local g = s.grid[c][r]
        if g and not g.want then dx, dy = s.Pos(c, r) end
      end end
      for i = 1, 30 do if Done() then break end Click(dx, dy) Tick(0.05) end
    ''')


def knots(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      for _, n in ipairs(s.nodes) do
        if Done() then break end
        Click(n.p[1], n.p[2]) Tick(0.02)
        Move(80 + (n.gx - 1) * 80, 100 + (n.gy - 1) * 100) Tick(0.02)
        Up() Tick(0.02)
      end
    ''')


def scales_win(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      local left = s.idol
      for i = #s.weights, 1, -1 do
        local w = s.weights[i]
        if w.v <= left then left = left - w.v Click(w.x, w.y) Tick(0.05) end
      end
      Click(s.px, 170) Tick(0.1)
    ''')


def scales_lose(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      for i = 1, 6 do if Done() then break end Click(s.px, 170) Tick(0.2) end
    ''')


def drum_win(L):
    L.execute('''
      local s = DnDGame_State
      for i = 1, 2000 do
        if Done() then break end
        Tick(0.01)
        for _, b in ipairs(s.beats) do
          if not b.done and math.abs(GetTime() - b.t) < 0.02 then
            local d = s.drums[b.d] Click(d.x, d.y)
          end
        end
      end
    ''')


def drum_lose(L):
    L.execute("for i = 1, 30 do if Done() then break end Tick(0.5) end")


def stack_win(L):
    L.execute('''
      local s = DnDGame_State
      for i = 1, 4000 do
        if Done() then break end
        Tick(0.01)
        if s.ready() and math.abs(s.swingX() - s.topX()) < 6 then Click(200, 150) Tick(0.05) end
      end
    ''')


def stack_lose(L):
    L.execute('''
      local s = DnDGame_State
      for i = 1, 4000 do
        if Done() then break end
        Tick(0.01)
        if s.ready() and math.abs(s.swingX() - s.topX()) > 80 then Click(200, 150) Tick(0.05) end
      end
    ''')


MAZE_STEER = '''
  local s = DnDGame_State
  -- a grid path round the holes, then steer along it: tilt = the velocity wanted less the velocity had
  local function Path(fromx, fromy, tox, toy, avoid)
    local cs = 10
    local function Free(x, y)
      if x < 26 or x > 374 or y < 34 or y > 280 then return false end
      for _, h in ipairs(s.holes) do if h ~= avoid and math.sqrt((x - h.x) ^ 2 + (y - h.y) ^ 2) < 30 then return false end end
      return true
    end
    local function K(c, r) return c * 1000 + r end
    local sc, sr = math.floor(fromx / cs), math.floor(fromy / cs)
    local tc, tr = math.floor(tox / cs), math.floor(toy / cs)
    local prev, q, head = { [K(sc, sr)] = false }, { { sc, sr } }, 1
    while head <= #q do
      local p = q[head] head = head + 1
      if p[1] == tc and p[2] == tr then break end
      for _, d in ipairs({ { 1, 0 }, { -1, 0 }, { 0, 1 }, { 0, -1 }, { 1, 1 }, { 1, -1 }, { -1, 1 }, { -1, -1 } }) do
        local nc, nr = p[1] + d[1], p[2] + d[2]
        if prev[K(nc, nr)] == nil and (Free(nc * cs + 5, nr * cs + 5) or (math.abs(nc - tc) <= 2 and math.abs(nr - tr) <= 2)) then
          prev[K(nc, nr)] = p table.insert(q, { nc, nr })
        end
      end
    end
    local out, p = {}, { tc, tr }
    while p do table.insert(out, 1, { p[1] * cs + 5, p[2] * cs + 5 }) p = prev[K(p[1], p[2])] end
    return out
  end
  function Steer(tox, toy, avoid, speed)
    local path = Path(select(1, s.ball()), select(2, s.ball()), tox, toy, avoid)
    for i = 1, 3000 do
      if Done() then return end
      local bx, by, vx, vy = s.ball()
      local best, bi = 1e9, 1
      for k, p in ipairs(path) do local d = (p[1] - bx) ^ 2 + (p[2] - by) ^ 2 if d < best then best, bi = d, k end end
      local wp = path[math.min(#path, bi + 3)]
      local dx, dy = wp[1] - bx, wp[2] - by
      local l = math.max(1, math.sqrt(dx * dx + dy * dy))
      local wvx, wvy = dx / l * (speed or 35), dy / l * (speed or 35)
      local tx, ty = (wvx - vx) / 25, (wvy - vy) / 25
      Move(200 + tx * 150, 150 + ty * 150)
      Tick(0.02)
      if math.sqrt((tox - bx) ^ 2 + (toy - by) ^ 2) < 6 then return end
    end
  end
'''


def maze_win(L):
    L.execute("Tick(0.8)" + MAZE_STEER + "Steer(DnDGame_State.gx, DnDGame_State.gy)")


def maze_lose(L):
    L.execute("Tick(0.8)" + MAZE_STEER + '''
      for k = 1, 4 do
        if Done() then break end
        Tick(1.0)
        local h = s.holes[1]
        Steer(h.x, h.y, h, 70)
      end
    ''')


def rats_win(L):
    L.execute('''
      local s = DnDGame_State
      for i = 1, 2000 do
        if Done() then break end
        Tick(0.02)
        for _, r in ipairs(s.rats()) do if r.ring and GetTime() - r.born > 0.1 then Click(r.x, r.y) break end end
      end
    ''')


def rats_lose(L):
    L.execute("for i = 1, 60 do if Done() then break end Tick(0.5) end")


def mosaic(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      for k, t in ipairs(s.tiles) do
        local c, r = (k - 1) % s.n, math.floor((k - 1) / s.n)
        for _ = 1, (4 - t.q) % 4 do Click(s.ox + (c + 0.5) * s.cs, s.oy + (r + 0.5) * s.cs) Tick(0.03) end
      end
    ''')


def dive_win(L):
    L.execute('''
      local s = DnDGame_State
      for attempt = 1, 4 do
        if Done() then break end
        Move(s.fx, 150)
        for i = 1, 400 do Tick(0.02) local x, y, c, b = s.me() if math.abs(x - s.fx) < 2 and b > 0.99 then break end end
        -- wait for the column to clear of jellies
        for i = 1, 400 do
          local clear = true
          for _, j in ipairs(s.jellies()) do if math.abs(j.x - s.fx) < 70 then clear = false end end
          if clear then break end
          Tick(0.02)
        end
        Click(s.fx, 150)
        for i = 1, 500 do Tick(0.02) local x, y, c = s.me() if c or Done() then break end end
        Up()
        for i = 1, 500 do Tick(0.02) if Done() then break end local x, y, c = s.me() if not c then break end end
      end
    ''')


def dive_lose(L):
    L.execute('''
      local s = DnDGame_State
      local far = s.fx < 200 and 380 or 20
      for i = 1, 4 do if Done() then break end Click(far, 280) for k = 1, 700 do Tick(0.02) if Done() then break end end end
    ''')


def climb_win(L):
    L.execute('''
      local s = DnDGame_State
      for i = 1, 30 do
        if Done() then break end
        local holds, t = s.holds()
        Click(holds[t].x, holds[t].y) Tick(0.2)
      end
    ''')


def climb_lose(L):
    L.execute('''
      local s = DnDGame_State
      for i = 1, 30 do
        if Done() then break end
        local holds, t = s.holds()
        local w = t % #holds + 1
        Click(holds[w].x, holds[w].y) Tick(0.2)
      end
    ''')


def smoke_win(L):
    L.execute('''
      local s = DnDGame_State
      Click(200, 150)
      for i = 1, 2000 do
        if Done() then break end
        local best
        for _, b in ipairs(s.bees) do if b.x and (not best or b.mood > best.mood) then best = b end end
        if best then Move(best.x, best.y) end
        Tick(0.02)
      end
      Up()
    ''')


def smoke_lose(L):
    L.execute("for i = 1, 80 do if Done() then break end Tick(0.5) end")


FLOOR_HELP = '''
  local s = DnDGame_State
  SPRUNG = SPRUNG or {}
  local function Around(c, r, fn) for dc = -1, 1 do for dr = -1, 1 do if dc ~= 0 or dr ~= 0 then fn(c + dc, r + dr) end end end end
  local function In(c, r) return c >= 1 and c <= s.cols and r >= 1 and r <= s.rows end
  -- a walk over safe stones from the open ground to a stone that passes the test
  function Walk(goal)
    local prev, q, head = {}, {}, 1
    for c = 1, s.cols do for r = 1, s.rows do
      if s.open[s.Key(c, r)] then prev[s.Key(c, r)] = false table.insert(q, { c, r }) end
    end end
    while head <= #q do
      local p = q[head] head = head + 1
      if goal(p[1], p[2]) then
        local out = {}
        while p do table.insert(out, 1, p) p = prev[s.Key(p[1], p[2])] end
        for _, cell in ipairs(out) do
          if not s.open[s.Key(cell[1], cell[2])] and not Done() then local x, y = s.Pos(cell[1], cell[2]) Click(x, y) Tick(0.03) end
        end
        return true
      end
      Around(p[1], p[2], function(c, r)
        if In(c, r) and prev[s.Key(c, r)] == nil and not s.trap[s.Key(c, r)] then prev[s.Key(c, r)] = p table.insert(q, { c, r }) end
      end)
    end
    return false
  end
'''


def floor_win(L):
    L.execute("Tick(0.2)" + FLOOR_HELP + "Walk(function(c, r) return c == s.cols end)")


def floor_lose(L):
    L.execute("Tick(0.2)" + FLOOR_HELP + '''
      for k = 1, 4 do
        if Done() then break end
        local tc, tr
        Walk(function(c, r)
          local near
          Around(c, r, function(a, b) if s.trap[s.Key(a, b)] and not SPRUNG[s.Key(a, b)] then near = { a, b } end end)
          if near then tc, tr = near[1], near[2] return true end
        end)
        if tc and not Done() then SPRUNG[s.Key(tc, tr)] = true local x, y = s.Pos(tc, tr) Click(x, y) Tick(0.3) end
      end
    ''')


def dye_win(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      for i, j in ipairs(s.jars) do for _ = 1, s.want[i] do if not Done() then Click(j.x, j.y) Tick(0.05) end end end
    ''')


def dye_lose(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      for k = 1, 4 do
        if Done() then break end
        local j = s.jars[1] Click(j.x, j.y) Tick(0.05)
        Click(350, 214) Tick(0.2)
      end
    ''')


CRATES_PLAN = '''
  local s = DnDGame_State
  local B = s.blocks
  local function Enc(p) return table.concat(p, ",") end
  function Plan()
    local start = {}
    for i, b in ipairs(B) do start[i] = b.horiz and b.c or b.r end
    local seen, q, head = { [Enc(start)] = { false } }, { start }, 1
    while head <= #q do
      local p = q[head] head = head + 1
      if p[1] + B[1].len - 1 == 6 then
        local moves, e = {}, Enc(p)
        while seen[e][1] do table.insert(moves, 1, seen[e][2]) e = seen[e][1] end
        return moves
      end
      local occ = {}
      for i, b in ipairs(B) do for k = 0, b.len - 1 do occ[(b.horiz and p[i] + k or b.c) * 10 + (b.horiz and b.r or p[i] + k)] = true end end
      for i, b in ipairs(B) do
        for _, dir in ipairs({ -1, 1 }) do
          local pos = p[i]
          while true do
            local np = pos + dir
            if np < 1 or np + b.len - 1 > 6 then break end
            local cell = dir > 0 and np + b.len - 1 or np
            if occ[(b.horiz and cell or b.c) * 10 + (b.horiz and b.r or cell)] then break end
            pos = np
            local nq = {} for j = 1, #p do nq[j] = p[j] end nq[i] = pos
            local e = Enc(nq)
            if not seen[e] then seen[e] = { Enc(p), { i, pos } } table.insert(q, nq) end
          end
        end
      end
    end
  end
  function Drag(i, pos)
    local b = B[i]
    local cur = b.horiz and b.c or b.r
    local x = s.ox + ((b.horiz and b.c or b.c) - 0.5) * s.cs
    local y = s.oy + ((b.horiz and b.r or b.r) - 0.5) * s.cs
    Click(x, y) Tick(0.02)
    if b.horiz then Move(x + (pos - cur) * s.cs, y) else Move(x, y + (pos - cur) * s.cs) end
    Tick(0.02) Up() Tick(0.05)
  end
'''


def crates_win(L):
    L.execute("Tick(0.2)" + CRATES_PLAN + '''
      local plan = Plan()
      for _, m in ipairs(plan or {}) do if Done() then break end Drag(m[1], m[2]) end
    ''')


def crates_lose(L):
    L.execute("Tick(0.2)" + CRATES_PLAN + '''
      for i = 2, #B do
        local b = B[i]
        local before = b.horiz and b.c or b.r
        for _, d in ipairs({ 1, -1 }) do
          if (b.horiz and b.c or b.r) == before then Drag(i, before + d) end
        end
        local after = b.horiz and b.c or b.r
        if after ~= before then
          for k = 1, 40 do if Done() then break end Drag(i, before) if Done() then break end Drag(i, after) end
          break
        end
      end
    ''')


def sneak_win(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      local wps = {}
      if #s.guards == 1 then wps = { { 200, 14 }, { s.gx, s.gy } } else wps = { { 30, 16 }, { 380, 16 }, { s.gx, s.gy } } end
      local down = false
      for _, wp in ipairs(wps) do
        for i = 1, 3000 do
          if Done() then break end
          local x, y = s.me()
          local d = math.sqrt((wp[1] - x) ^ 2 + (wp[2] - y) ^ 2)
          if d < 3 then break end
          local ux, uy = (wp[1] - x) / d, (wp[2] - y) / d
          local danger = false
          for k = 1, 12 do
            local t = k * 0.06
            local px, py = x + ux * math.min(d, s.speed * t), y + uy * math.min(d, s.speed * t)
            if s.Lit(px, py, t) then danger = true end
          end
          local hereSoon = false
          for k = 0, 6 do if s.Lit(x, y, k * 0.06) then hereSoon = true end end
          Move(wp[1], wp[2])
          local want = (not danger) or hereSoon
          if want and not down then Click(wp[1], wp[2]) down = true elseif not want and down then Up() down = false end
          Tick(0.02)
        end
      end
      if down then Up() end
    ''')


def sneak_lose(L):
    L.execute('''
      Tick(0.2)
      local s = DnDGame_State
      local g = s.guards[1]
      for k = 1, 4 do
        if Done() then break end
        Click(g.x, g.y)
        for i = 1, 300 do Tick(0.02) if Done() then break end end
        Up() Tick(1.2)
      end
    ''')


def sling_win(L):
    L.execute('''
      local s = DnDGame_State
      for shot = 1, 6 do
        if Done() then break end
        for i = 1, 200 do Tick(0.02) if s.ready() then break end end
        local ba, bp, bd = 0.5, 0.5, 1e9
        for a = 0.1, 1.38, 0.01 do for p = 0, 1, 0.02 do
          local d = s.Sim(a, p) if d < bd then ba, bp, bd = a, p, d end
        end end
        Move(s.ox + math.cos(ba) * 100, s.oy - math.sin(ba) * 100)
        Click(s.ox + math.cos(ba) * 100, s.oy - math.sin(ba) * 100)
        for i = 1, 400 do Tick(0.005) if math.abs(s.power() - bp) < 0.006 then break end end
        Up()
        for i = 1, 300 do Tick(0.02) if Done() or s.ready() then break end end
      end
    ''')


def sling_lose(L):
    L.execute('''
      local s = DnDGame_State
      for shot = 1, 8 do
        if Done() then break end
        Move(s.ox + 100, s.oy + 50)
        Click(s.ox + 100, s.oy + 50) Tick(0.04) Up()
        for i = 1, 300 do Tick(0.02) if Done() or s.ready() then break end end
      end
    ''')


def stars_win(L):
    L.execute('''
      Tick(0.2)
      for _, st in ipairs(DnDGame_State.stars) do if st.part and not Done() then Click(st.x, st.y) Tick(0.05) end end
    ''')


def stars_lose(L):
    L.execute('''
      Tick(0.2)
      for _, st in ipairs(DnDGame_State.stars) do if not st.part and not Done() then Click(st.x, st.y) Tick(0.05) end end
    ''')


_PUZZLES = (("mirror", mirror_win, mirror_lose), ("scales", scales_win, scales_lose), ("drum", drum_win, drum_lose),
            ("stack", stack_win, stack_lose), ("maze", maze_win, maze_lose), ("rats", rats_win, rats_lose),
            ("dive", dive_win, dive_lose), ("climb", climb_win, climb_lose), ("smoke", smoke_win, smoke_lose),
            ("floor", floor_win, floor_lose), ("dye", dye_win, dye_lose), ("crates", crates_win, crates_lose),
            ("sneak", sneak_win, sneak_lose), ("sling", sling_win, sling_lose), ("stars", stars_win, stars_lose))
NEW_GAMES3 = tuple(
    [("knots", "knots", 0, knots, "1"), ("mosaic", "mosaic", 0, mosaic, "1")]
    + [(f"{k} win {'hard' if lv else 'easy'}", k, lv, win, "1") for k, win, _ in _PUZZLES for lv in (0, 1)]
    + [(f"{k} lose", k, 1, lose, "0") for k, _, lose in _PUZZLES])
