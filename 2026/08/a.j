#!/usr/bin/env -S bash -c 'nix run nixpkgs/26.11#j -- a.j'

NB. https://www.jsoftware.com/help/dictionary/vocabul.htm
NB. https://www.jsoftware.com/help/jforc/continuing_to_write_in_j.htm#_Toc191734364

input =. 1!:1 <'input'
shifted =. (,. 2 + I.':' = input) |.!.'#' input
data =. (LF i.~"(0 1) shifted) {."(0 1) shifted

seed   =:    0 { data
start  =: ". 1 { data
length =: ". 2 { data

atI =: 3 : 0
if. y < #seed
  do. y { seed
  else.
    s =. y - #seed
    n =. <. 2 %~ 1 + %: 1 + 4 * 2*s
    l =. <. s - 2 %~ n * n-1
    atI n+_1 + n - l+1
end.
)

solveFrom =: 3 : 'atI"(0) _1 + start + y + i. length'

echo solveFrom 0
echo solveFrom 100000000000000
