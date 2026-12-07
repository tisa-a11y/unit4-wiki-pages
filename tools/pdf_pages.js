// Read a PDF with macOS PDFKit. No packages, no compiler: run it with the osascript that ships with macOS.
//   osascript -l JavaScript tools/pdf_pages.js count FILE.pdf          -> page count
//   osascript -l JavaScript tools/pdf_pages.js text  FILE.pdf          -> JSON array, the text of each page
//   osascript -l JavaScript tools/pdf_pages.js png   FILE.pdf PAGE OUT.png [WIDTH]   -> one page as a picture (PAGE counts from 1)
// Used by tools/build_plan_packets.py --check for the word-for-word comparison, and to look at pages.
ObjC.import('Foundation'); ObjC.import('PDFKit'); ObjC.import('AppKit');
function run(argv){
  const mode=argv[0], file=argv[1];
  const doc=$.PDFDocument.alloc.initWithURL($.NSURL.fileURLWithPath(file));
  if(!doc || (doc.isNil && doc.isNil())) throw new Error('cannot open '+file);
  const n=doc.pageCount;
  if(mode==='count') return String(n);
  if(mode==='text'){
    const out=[];
    for(let i=0;i<n;i++){const s=doc.pageAtIndex(i).string; out.push(s&&!s.isNil()?s.js:'');}
    return JSON.stringify(out);
  }
  if(mode==='png'){
    const i=parseInt(argv[2],10)-1, outp=argv[3], w=parseInt(argv[4]||'1400',10);
    const page=doc.pageAtIndex(i), r=page.boundsForBox($.kPDFDisplayBoxMediaBox);
    const h=Math.round(w*r.size.height/r.size.width);
    const img=page.thumbnailOfSizeForBox($.NSMakeSize(w,h),$.kPDFDisplayBoxMediaBox);
    const rep=$.NSBitmapImageRep.imageRepWithData(img.TIFFRepresentation);
    rep.representationUsingTypeProperties($.NSBitmapImageFileTypePNG,$()).writeToFileAtomically(outp,true);
    return outp;
  }
  throw new Error('mode must be count, text or png');
}
