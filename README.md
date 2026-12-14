# frame-gap-check

Find missing frames before assembling a render. Python 3.9+, standard library only.
連番画像の欠番を調べます。画像の中身は読み込まず、ファイルも変更しません。

```sh
python frame_gap.py ./renders
```

For `shot_001.exr`, `shot_004.exr` and `shot_006.exr` the output is

```text
shot_#.exr 2-3
shot_#.exr 5
```

Scans one directory. Groups files by exact prefix and case-insensitive extension.
Supports PNG, JPG/JPEG, EXR, TIF/TIFF, WebP and DPX with 1–18 trailing digits.
Padding is ignored. Only gaps between observed frames can be detected.

Exit 1 means gaps found, 2 means an argument or directory error.
Exit 0 is silent and includes folders with no matching files.

Run tests with `python -m unittest -v`. Bug reports with sample filenames are welcome.

## 0BSD License

Copyright (C) 2026 FLCLsuki

Permission to use, copy, modify, and/or distribute this software for any purpose with or without fee is hereby granted.

THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES WITH REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF MERCHANTABILITY AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY SPECIAL, DIRECT, INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES WHATSOEVER RESULTING FROM LOSS OF USE, DATA OR PROFITS, WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR OTHER TORTIOUS ACTION, ARISING OUT OF OR IN CONNECTION WITH THE USE OR PERFORMANCE OF THIS SOFTWARE.
