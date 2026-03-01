# LoongArch64 Binary Ninja Plugin

![image info](img/binja.png)

## Overview
This plugin adds support for reverse engineering LoongArch64 binaries to Binary Ninja. The disassembler has been developed using the instruction definitions as found in QEMU. As not all instructions of LoongArch are properly documented, there will be a few ones missing.

## Installation
Clone the repository to the Binary Ninja Plugin folder. It can be found via: `Plugins -> Open Plugins Folder`.

## Future Improvements
### LLIL
The decompiler support is still in its very early stages. There are a lot more instructions which need to be represented in LLIL, especially LSX and LASX instructions.

### ELF Relocations
Binary Ninja does not properly resolve the relocations for LoongArch, so we use a custom relocation implementation.

## Contributing
Contributes to extend the plugin are welcome. Please feel free to create a pull request.