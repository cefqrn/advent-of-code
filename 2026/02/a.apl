#!/usr/bin/env -S bash -c 'nix run nixpkgs#gnuapl -- -f a.apl <input --OFF'

⍝ https://tryapl.org/
⍝ https://aplmooc.fi/
⍝ https://docs.dyalog.com/20.0/language-reference-guide/system-functions/character-input-output/

i←1,'roygbv'⍳⍞
{+/ 1 + 6 | 2{⍵-⍺+1}/ ⍵}¨ i i[⍋{6|-⍵-1}i]
