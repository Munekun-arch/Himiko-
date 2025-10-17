# Himiko 開発プロジェクト

Himiko は、日本語で記述したコードを UEFI アプリケーション用の C 言語に変換するコンバータおよび実行環境の開発プロジェクトです。    
このリポジトリでは、Susanoo OS のブート環境に統合するための基盤を構築しています。

## 構成

- `src/` — Himiko コンバータ (Python)
- `uefi/` — EDK2 向けの HelloHimiko アプリケーション
- `out/` — 生成された .c ファイル
- `fd.img` — QEMU 用 FAT イメージ
- `OVMF_VARS.fd` — QEMU 用 NVRAM

## ビルド手順

```bash
# 1. Himikoで .hmk → .c に変換
python3 src/himiko.py src/tests/hello.hmk out/HelloHimikoApp.c

# 2. EDK2でビルド
cd ~/edk2
source edksetup.sh
build -p ~/SusanooOS/SusanooLoader/SusanooLoader.dsc -a X64 -t GCC5 -m HelloHimiko/HelloHimiko.inf

# 3. FATイメージに配置
sudo mount -o loop fd.img mnt
sudo mkdir -p mnt/EFI/BOOT
sudo cp ~/SusanooOS/Build/SusanooLoader/DEBUG_GCC5/X64/HelloHimikoApp.efi mnt/EFI/BOOT/BOOTX64.EFI
sudo umount mnt

# 4. QEMUで起動
qemu-system-x86_64 \
    -drive if=pflash,format=raw,readonly=on,file=/usr/share/OVMF/OVMF_CODE_4M.fd \
    -drive if=pflash,format=raw,file=OVMF_VARS.fd \
    -drive file=fd.img,format=raw \
    -m 2048 \
    -serial stdio \
    -net none
