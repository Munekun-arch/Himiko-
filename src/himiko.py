import sys

def himiko_to_c(src):
    lines = src.splitlines()
    out = [
        '#include <Uefi.h>',
        '#include <Library/UefiLib.h>',
        '#include <Library/UefiApplicationEntryPoint.h>',
        '',
        'EFI_STATUS',
        'EFIAPI',
        'UefiMain (',
        '   IN EFI_HANDLE ImageHandle,',
        '   IN EFI_SYSTEM_TABLE *SystemTable',
        ') {'
    ]
    for line in lines:
        line = line.strip()
        if line.startswith('もし'):
            cond = line.replace('もし', '').replace('なら', '').strip()
            out.append(f'   if ({cond}) {{')
        elif line.startswith('表示'):
            msg = line.replace('表示', '').strip('「」')
            out.append(f'       Print(L"{msg}\\n");')
        elif line.startswith('終わり'):
            out.append('    }')
    out.append('    return EFI_SUCCESS;')
    out.append('}')
    return '\n'.join(out)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: himiko.py <input.hmk> <output.c>")
        sys.exit(1)
    src_file, c_file = sys.argv[1], sys.argv[2]
    with open(src_file, 'r', encoding='utf-8') as f:
        src = f.read()
    c_code = himiko_to_c(src)
    with open(c_file, 'w', encoding='utf-8') as f:
        f.write(c_code)





