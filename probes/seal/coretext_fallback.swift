// Ask CoreText which font it falls back to for each character, as editors like Sublime Text do.
import CoreText
import Foundation
let base = CTFontCreateWithName("Menlo" as CFString, 14, nil)
for arg in CommandLine.arguments.dropFirst() {
    let scalar = UnicodeScalar(UInt32(arg, radix: 16)!)!
    let text = String(Character(scalar)) as CFString
    let font = CTFontCreateForString(base, text, CFRange(location: 0, length: CFStringGetLength(text)))
    var glyphs = [CGGlyph](repeating: 0, count: 2)
    var units = Array(String(Character(scalar)).utf16)
    let found = CTFontGetGlyphsForCharacters(font, &units, &glyphs, units.count)
    print("U+\(arg)", CTFontCopyPostScriptName(font), found ? "glyph \(glyphs[0])" : "NO GLYPH")
}
