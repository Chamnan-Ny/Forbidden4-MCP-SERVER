# spacegame

> Companion write-up derived from a structured playbook.
> Technique ID: `TECH-854683E509412A04`
> Repository: downunderctf/Challenges_2023_Public
> Original path: rev/spacegame/solve/solve.md
> Source: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/rev/spacegame/solve/solve.md
> License: not stated
> Validation: unverified
> Verification: imported
> Category: reverse_engineering

**Category:** `reverse_engineering`
**Subcategory:** `binary_patching`
**Platform:** Challenges 2023 Public
**Difficulty:** 

## Description

The game is a LOVE2D packed executable with obfuscated lua scripts. Open the exe as a zipfile and extract the contents. We are going to inspect Player.lua. Remove the return keyword and add the following below Player.lua to debug the program globals (modified from https://stackoverflow.com/a/41943392): You will see there is a variable named Player that has a kill function. What happens if we override it with nop? Recompile the game and you can now play invincible.

## Concept

The game is a LOVE2D packed executable with obfuscated lua scripts. Open the exe as a zipfile and extract the contents. We are going to inspect Player.lua. Remove the return keyword and add the following below Player.lua to debug the program globals (modified from https://stackoverflow.com/a/41943392): You will see there is a variable named Player that has a kill function. What happens if we override it with nop? Recompile the game and you can now play invincible.

## Objective

Reproduce the documented solution for spacegame and recover the flag.

## Validation Notes

Extracted from a public write-up; not independently reproduced or executed in a challenge environment.

## Indicators

- Documented command 1
- Documented command 2

## Phases

### analysis: Documented command 1

Run the documented command 1 and inspect its output.

Documented artifact:
function tprint (tbl, indent)
  if not indent then indent = 0 end
  if indent > 4 then
  	return ""
  end
  local toprint = string.rep(" ", indent) .. "{\r\n"
  indent = indent + 2 
  for k, v in pairs(tbl) do
    toprint = toprint .. string.rep(" ", indent)
    if (type(k) == "number") then
      toprint = toprint .. "[" .. k .. "] = "
    elseif (type(k) == "string") then
      toprint = toprint  .. k ..  "= "   
    end
    if (type(v) == "number") then
      toprint = toprint .. v .. ",\r\n"
    elseif (type(v) == "string") then
      toprint = toprint .. "\"" .. v .. "\",\r\n"
    elseif (type(v) == "table") then
      toprint = toprint .. tprint(v, indent + 2) .. ",\r\n"
    else
      toprint = toprint .. "\"" .. tostring(v) .. "\",\r\n"
    end
  end
  toprint = toprint .. string.rep(" ", indent-2) .. "}"
  return toprint
end

print(tprint(_G))

### exploitation: Documented command 2

Run the documented command 2 and inspect its output.

**Expected:** function Player:kill() end

## Source

- Repository: `downunderctf/Challenges_2023_Public`
- Path: `rev/spacegame/solve/solve.md`
- Commit: `b48f83db2984bc7fa2ec7879a32d7efb1be8d333`
- URL: https://github.com/downunderctf/Challenges_2023_Public/blob/b48f83db2984bc7fa2ec7879a32d7efb1be8d333/rev/spacegame/solve/solve.md

This companion is a derived methodology document, not a copy of the
original article. See the source URL for the author's full text.
