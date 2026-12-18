# Copyright 2021 Google Sans Authors

# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at

#     http://www.apache.org/licenses/LICENSE-2.0

# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from pathlib import Path

from fontTools.ttLib import TTFont

for font_path in (
    "fonts/static/GoogleSans-Bold.ttf",
    "fonts/static/GoogleSans-BoldItalic.ttf",
    "fonts/static/GoogleSans-Italic.ttf",
    "fonts/static/GoogleSans-Medium.ttf",
    "fonts/static/GoogleSans-MediumItalic.ttf",
    "fonts/static/GoogleSans-Regular.ttf",
    "fonts/static/GoogleSansText-Bold.ttf",
    "fonts/static/GoogleSansText-BoldItalic.ttf",
    "fonts/static/GoogleSansText-Italic.ttf",
    "fonts/static/GoogleSansText-Medium.ttf",
    "fonts/static/GoogleSansText-MediumItalic.ttf",
    "fonts/static/GoogleSansText-Regular.ttf",
    "fonts/variable/GoogleSans-Italic[GRAD,opsz,wght].ttf",
    "fonts/variable/GoogleSans[GRAD,opsz,wght].ttf",
):
    font = TTFont(font_path)
    font_glyphsetdef = Path(
        "qa/definitions", Path(font_path).with_suffix(".ttf.glyphsetdef").name
    )
    with open(font_glyphsetdef, "w+") as f:
        f.write("\n".join(font.getGlyphOrder()))
        f.write("\n")
