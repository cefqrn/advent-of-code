{
  description = "A very basic flake";

  inputs = {
    nixpkgs.url = "github:NixOS/nixpkgs/26.11";
  };

  outputs = inputs: {
    devShell = builtins.mapAttrs (system: pkgs: pkgs.mkShell {
      packages = [
        (pkgs.python3.withPackages (python-pkgs: [
          python-pkgs.z3-solver
        ]))
      ];
    }) inputs.nixpkgs.legacyPackages;
  };
}
