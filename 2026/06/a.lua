#!/usr/bin/env -S bash -c 'nix run nixpkgs/26.11#lua -- a.lua'

-- oop: https://www.lua.org/pil/16.html
-- metamethods: https://gist.github.com/oatmealine/655c9e64599d0f0dd47687c1186de99f
-- varargs: https://stackoverflow.com/a/48274476


local function get_with_default(t, key, default)
  local currentValue = t[key]
  if currentValue ~= nil then
    return currentValue
  end

  t[key] = default
  return default
end

local Set = {}
Set.__index = Set
function Set:create()
  local o = {}
  o.size = 0
  o.elements = {}
  return setmetatable(o, self)
end
function Set:create_with(...)
  local result = Set:create()
  for _, k in ipairs({...}) do
    result:insert(k)
  end
  return result
end
function Set:insert(key)
  if self.elements[key] then return false end

  self.elements[key] = true
  self.size = self.size + 1
  return true
end
function Set:__band(other)
  if #other < #self then return other:__band(self) end

  local result = Set:create()
  for k in pairs(self) do
    if other.elements[k] then
      result:insert(k)
    end
  end
  return result
end
function Set:without(element)
  return self - Set:create_with(element)
end
function Set:contains(element)
  return self.elements[element]
end
function Set:__sub(other)
  local result = Set:create()
  for k in pairs(self) do
    if not other.elements[k] then
      result:insert(k)
    end
  end
  return result
end
function Set:as_array()
  local result = {}
  for k in pairs(self) do
    table.insert(result, k)
  end
  return result
end
function Set:__pairs()
  return pairs(self.elements)
end
function Set:__len()
  return self.size
end

local function get_common_neighbor(a, b, connections, ignoring)
  local aNeighbors = connections[a]
  local bNeighbors = connections[b]

  for k in pairs((connections[a] & connections[b]) - ignoring) do
    return k
  end

  return nil
end


-- parse input
local connections = {}
for line in io.lines("input") do
  local numbers = line:gmatch("%d+")
  key = tonumber(numbers())

  local values = get_with_default(connections, key, Set:create())
  connections[key] = values
  while true do
    local value = numbers()
    if value == nil then break end
    value = tonumber(value)

    values:insert(value)
    get_with_default(connections, value, Set:create()):insert(key)
  end
end


-- find any diagonal across the square
local diagonal = {}
do
  local corner
  for k, v in pairs(connections) do
    if #v == 2 then
      corner = k
      break
    end
  end
  table.insert(diagonal, corner)

  local a, b
  while true do
    local neighbors = connections[corner] - Set:create_with(a, b)
    if #neighbors < 2 then
      break
    end

    a, b = table.unpack(neighbors:as_array())
    local newCorner = (connections[a] & connections[b]):without(corner)
    for k in pairs(newCorner) do
      corner = k
      table.insert(diagonal, corner)
    end
  end
end

-- middle of the square is also the middle of the diagonal
-- one based indexing lol
print("part 1:", diagonal[#diagonal // 2 + 1])


local coordinates = {}
for k, v in ipairs(diagonal) do
  coordinates[v] = {k, k}
end

local function expand_diagonal(toBottomLeft)
  local currentDiagonal = diagonal
  for i=1, #diagonal do
    local newDiagonal = {}
    local diagonalLength = #currentDiagonal
    local prev
    for k, v in ipairs(currentDiagonal) do
      if k == diagonalLength then break end
      local a, b = currentDiagonal[k], currentDiagonal[k + 1]

      local new
      for candidate in pairs(connections[a] & connections[b]) do
        if coordinates[candidate] == nil then
          if not prev then
            new = candidate
            break
          elseif #(connections[prev] & connections[candidate]) == 2 then
            new = candidate
            break
          end
        end
      end
      assert(new)
      assert(coordinates[new] == nil)
      prev = new
      table.insert(newDiagonal, new)

      coordinates[new] = toBottomLeft and {i + k, k} or {k, i + k}
    end
    currentDiagonal = newDiagonal
  end
end

-- expand the diagonal into the full square
-- x..
-- #x.
-- ##x
expand_diagonal(true)
-- x##
-- xx#
-- xxx
expand_diagonal(false)

--[[
ax1 + by1 + c = 47
dx1 + ey1 + f = 30
ax2 + by2 + c = 29
dx2 + ey2 + f = 59
ax3 + by3 + c = 56
dx3 + ey3 + f = 35


  a   b   c   d   e   f
 x1  y1   1             = 47
             x1  y1   1 = 30
 x2  y2   1             = 29
             x2  y2   1 = 59
 x3  y3   1             = 56
             x3  y3   1 = 35


  a   b   c
 x1  y1   1 = 47
 x2  y2   1 = 29
 x3  y3   1 = 56

  d   e   f
 x1  y1   1 = 30
 x2  y2   1 = 59
 x3  y3   1 = 35

solve with cramer's rule
--]]

x1, y1 = table.unpack(coordinates[1])
x2, y2 = table.unpack(coordinates[2])
x3, y3 = table.unpack(coordinates[3])

local det = x1*(y2*1 - 1*y3) - y1*(x2*1 - 1*x3) + 1*(x2*y3 - y2*x3)

-- keep them as multiples of the determinant to avoid floats
local a = 47*(y2*1 - 1*y3) - y1*(29*1 - 1*56) + 1*(29*y3 - y2*56)
local b = x1*(29*1 - 1*56) - 47*(x2*1 - 1*x3) + 1*(x2*56 - 29*x3)
local c = x1*(y2*56 - 29*y3) - y1*(x2*56 - 29*x3) + 47*(x2*y3 - y2*x3)

local d = 30*(y2*1 - 1*y3) - y1*(59*1 - 1*35) + 1*(59*y3 - y2*35)
local e = x1*(59*1 - 1*35) - 30*(x2*1 - 1*x3) + 1*(x2*35 - 59*x3)
local f = x1*(y2*35 - 59*y3) - y1*(x2*35 - 59*x3) + 30*(x2*y3 - y2*x3)

local coordinate_to_id = {}
for k, v in pairs(coordinates) do
  get_with_default(coordinate_to_id, v[1], {})[v[2]] = k
end

local x, y = table.unpack(coordinates[2026])
x, y = a*x + b*y + c, d*x + e*y + f
assert(x % det == 0)
assert(y % det == 0)

print("part 2:", string.format("%d,%d", x//det, y//det))
