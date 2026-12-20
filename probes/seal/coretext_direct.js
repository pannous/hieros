// osascript -l JavaScript probes/coretext_direct.js FONT HEX... : glyph id CoreText finds in FONT itself, and whether its character set claims the code point.
ObjC.import('CoreText');
ObjC.import('Foundation');
function run(argv) {
    const font = $.CTFontCreateWithName($(argv[0]), 14, null);
    const charset = $.CTFontCopyCharacterSet(font);
    return argv.slice(1).map(hex => {
        const codepoint = parseInt(hex, 16);
        const units = String.fromCodePoint(codepoint);
        const chars = Ref(); const glyphs = Ref();
        const buffer = $.NSString.stringWithString(units);
        const found = $.CTFontGetGlyphsForCharacters(font, [buffer.characterAtIndex(0), buffer.characterAtIndex(1)], glyphs, 2);
        const inCharset = $.CFCharacterSetIsLongCharacterMember(charset, codepoint);
        return `U+${hex} direct=${found} charset=${inCharset}`;
    }).join('\n');
}
