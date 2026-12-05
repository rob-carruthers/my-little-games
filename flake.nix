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
          pkgs.fontconfig
          pkgs.freetype
          pkgs.libGL
          pkgs.libglvnd
          pkgs.libpulseaudio
          pkgs.libX11
          pkgs.libXcursor
          pkgs.libXext
          pkgs.libXi
          pkgs.libXinerama
          pkgs.libXrandr
          pkgs.libXrender
          pkgs.libXxf86vm
          pkgs.openal
          pkgs.stdenv.cc.cc.lib # libstdc++ for manylinux wheels
          pkgs.zlib
        ];
      };
    };
}
