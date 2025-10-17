#include <Uefi.h>
#include <Library/UefiLib.h>
#include <Library/UefiApplicationEntryPoint.h>

EFI_STATUS
EFIAPI
UefiMain (
   IN EFI_HANDLE ImageHandle,
   IN EFI_SYSTEM_TABLE *SystemTable
) {
   if (1) {
      Print(L"ヒミコからこんにちは\n");
      Print(L"何かキーを押してください...\n");
      SystemTable->ConIn->Reset(SystemTable->ConIn, FALSE);
      EFI_INPUT_KEY Key;
      SystemTable->ConIn->ReadKeyStroke(SystemTable->ConIn, &Key);
    }
    return EFI_SUCCESS;
}
