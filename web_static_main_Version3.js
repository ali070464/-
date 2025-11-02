// Simple PDF viewer + fetches explanation per page.
// Assumes server endpoints:
// - /pdf/<pdf_name>  -> serves the PDF
// - /explanation/<pdf_name>/<page_num> -> returns JSON {exists: bool, content: string}

let pdfDoc = null;
let currentPdfName = null;
let pageNum = 1;
let pageRendering = false;
let pageNumPending = null;
const scale = 1.2;
const canvas = document.getElementById('pdf-canvas');
const ctx = canvas.getContext('2d');

function renderPage(num) {
  pageRendering = true;
  pdfDoc.getPage(num).then(function(page) {
    const viewport = page.getViewport({ scale: scale });
    canvas.height = viewport.height;
    canvas.width = viewport.width;
    const renderContext = {
      canvasContext: ctx,
      viewport: viewport
    };
    const renderTask = page.render(renderContext);
    renderTask.promise.then(function() {
      pageRendering = false;
      document.getElementById('page-num').textContent = pageNum;
      if (pageNumPending !== null) {
        renderPage(pageNumPending);
        pageNumPending = null;
      }
      // after render, load explanation
      loadExplanation(currentPdfName, pageNum);
    });
  });
}

function queueRenderPage(num) {
  if (pageRendering) {
    pageNumPending = num;
  } else {
    renderPage(num);
  }
}

function onPrevPage() {
  if (pageNum <= 1) return;
  pageNum--;
  queueRenderPage(pageNum);
}

function onNextPage() {
  if (pageNum >= pdfDoc.numPages) return;
  pageNum++;
  queueRenderPage(pageNum);
}

function loadPdf(pdfName) {
  currentPdfName = pdfName;
  const url = `/pdf/${encodeURIComponent(pdfName)}`;
  pdfjsLib.getDocument(url).promise.then(function(pdf) {
    pdfDoc = pdf;
    pageNum = 1;
    document.getElementById('page-count').textContent = pdfDoc.numPages;
    document.getElementById('page-num').textContent = pageNum;
    renderPage(pageNum);
  }).catch(function(err){
    alert("خطأ في تحميل PDF: " + err);
  });
}

function loadExplanation(pdfName, page) {
  const el = document.getElementById('explanation-content');
  el.textContent = "جارٍ تحميل الشرح...";
  fetch(`/explanation/${encodeURIComponent(pdfName)}/${page}`)
    .then(r => r.json())
    .then(j => {
      if (j.exists) {
        el.textContent = j.content;
      } else {
        el.textContent = "(لا توجد شروحات لهذه الصفحة بعد.)";
      }
    }).catch(e=>{
      el.textContent = "(فشل جلب الشرح: " + e + ")";
    });
}

// attach events
document.addEventListener('DOMContentLoaded', function(){
  document.querySelectorAll('.pdf-btn').forEach(btn=>{
    btn.addEventListener('click', ()=>{
      loadPdf(btn.dataset.pdf);
    });
  });
  document.getElementById('prev-page').addEventListener('click', onPrevPage);
  document.getElementById('next-page').addEventListener('click', onNextPage);
});