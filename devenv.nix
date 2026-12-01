{
  pkgs,
  lib,
  config,
  inputs,
  ...
}:

{
  languages.python = {
    enable = true;
    package = pkgs.python3.withPackages (ps: [
      ps.numpy
      ps.pandas
      ps.matplotlib
      ps.openpyxl
      ps.scipy
    ]);
  };
}
