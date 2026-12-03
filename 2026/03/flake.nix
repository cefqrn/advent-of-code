{
  description = "A very basic flake";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/26.05";
  };

  outputs = inputs: {
    devShell = builtins.mapAttrs (system: pkgs: pkgs.mkShell {
      packages = [
        pkgs.gnustep-base
        pkgs.gnustep-libobjc
        pkgs.clang
      ];
    }) inputs.nixpkgs.legacyPackages;
  };
}
