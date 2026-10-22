import AppKit
// Draws the launcher icon: lilac rounded square, snail-shell spiral, "Fr" label.
let out = CommandLine.arguments[1]
let sizes: [(String, Int)] = [("mdpi", 48), ("hdpi", 72), ("xhdpi", 96), ("xxhdpi", 144), ("xxxhdpi", 192)]
for (dpi, px) in sizes {
    let s = CGFloat(px)
    let rep = NSBitmapImageRep(bitmapDataPlanes: nil, pixelsWide: px, pixelsHigh: px, bitsPerSample: 8, samplesPerPixel: 4, hasAlpha: true, isPlanar: false, colorSpaceName: .deviceRGB, bytesPerRow: 0, bitsPerPixel: 0)!
    NSGraphicsContext.saveGraphicsState()
    NSGraphicsContext.current = NSGraphicsContext(bitmapImageRep: rep)
    let bg = NSBezierPath(roundedRect: NSRect(x: 0, y: 0, width: s, height: s), xRadius: s * 0.22, yRadius: s * 0.22)
    NSColor(calibratedRed: 0.357, green: 0.271, blue: 0.878, alpha: 1).setFill(); bg.fill()
    let shell = NSBezierPath(ovalIn: NSRect(x: s * 0.18, y: s * 0.30, width: s * 0.46, height: s * 0.46))
    NSColor(calibratedRed: 1.0, green: 0.718, blue: 0.612, alpha: 1).setFill(); shell.fill()
    let body = NSBezierPath(roundedRect: NSRect(x: s * 0.12, y: s * 0.18, width: s * 0.74, height: s * 0.16), xRadius: s * 0.08, yRadius: s * 0.08)
    NSColor(calibratedRed: 0.549, green: 0.851, blue: 0.722, alpha: 1).setFill(); body.fill()
    let text = "Fr" as NSString
    let font = NSFont.systemFont(ofSize: s * 0.26, weight: .heavy)
    let attrs: [NSAttributedString.Key: Any] = [.font: font, .foregroundColor: NSColor(calibratedRed: 0.17, green: 0.145, blue: 0.27, alpha: 1)]
    let ts = text.size(withAttributes: attrs)
    text.draw(at: NSPoint(x: s * 0.41 - ts.width / 2, y: s * 0.53 - ts.height / 2), withAttributes: attrs)
    NSGraphicsContext.restoreGraphicsState()
    let dir = "\(out)/mipmap-\(dpi)"
    try? FileManager.default.createDirectory(atPath: dir, withIntermediateDirectories: true)
    try! rep.representation(using: .png, properties: [:])!.write(to: URL(fileURLWithPath: "\(dir)/ic_launcher.png"))
}
print("icons ok")
