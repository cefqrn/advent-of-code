#!/usr/bin/env -S bash -c 'nix run nixpkgs#typst -- compile a.typ && xdg-open a.pdf'

#let data = read("input").split()

#let counts = (:)
#for num in data [
  #counts.insert(num, counts.at(num, default: 0) + 1)
]

#let sorted_keys = counts.keys().sorted(key: k => counts.at(k)).map(int)
#sorted_keys.slice(-3).product()
#sorted_keys.slice(0, 3).product()
