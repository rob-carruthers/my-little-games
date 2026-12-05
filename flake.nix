{
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs =
    { nixpkgs, ... }:
    let
      pkgs = nixpkgs.legacyPackages.x86_64-linux;
    in
    {
      devShells.x86_64-linux.default = pkgs.mkShell {
        packages = [
          pkgs.uv
          pkgs.python312
          pkgs.gcc
        ];
        env.UV_PYTHON_DOWNLOADS = "never";
        LD_LIBRARY_PATH = pkgs.lib.makeLibraryPath [
          pkgs.stdenv.cc.cc.lib # libstdc++ for manylinux wheels
          pkgs.zlib
          pkgs.libGL
          pkgs.libglvnd
          pkgs.libX11
          pkgs.libXext
          pkgs.libXi
          pkgs.libXrandr
          pkgs.libXcursor
          pkgs.libXinerama
          pkgs.libXxf86vm
          pkgs.fontconfig
          pkgs.freetype
          pkgs.libpulseaudio
          pkgs.openal
        ];
      };
    };
}
