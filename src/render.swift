import PDFKit
import AppKit
let args = CommandLine.arguments
let doc = PDFDocument(url: URL(fileURLWithPath: args[1]))!
let outDir = args[2]
for n in args[3...] {
    guard let i = Int(n), let page = doc.page(at: i - 1) else { continue }
    let b = page.bounds(for: .mediaBox)
    let img = page.thumbnail(of: NSSize(width: b.width * 1.6, height: b.height * 1.6), for: .mediaBox)
    let rep = NSBitmapImageRep(data: img.tiffRepresentation!)!
    try! rep.representation(using: .jpeg, properties: [.compressionFactor: 0.8])!.write(to: URL(fileURLWithPath: "\(outDir)/p\(i).jpg"))
    print("p\(i) annots:", page.annotations.map { "\($0.type ?? "?") \($0.contents ?? "")" })
}
