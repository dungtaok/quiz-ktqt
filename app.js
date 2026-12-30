(() => {
  const DATA = window.KTQT_DATA;
  const HISTORY_KEY = 'ktqt_kitty_exam_history_v1';

  const KITTY_QUOTES = [
    'Cố lên nào! Đạt A+ Kế toán quản trị nhé!',
    'Nhớ kỹ công thức Điểm hòa vốn: Q_hv = Định phí / Số dư đảm phí đơn vị!',
    'Biến phí đơn vị không đổi, tổng biến phí thay đổi theo sản lượng nhé!',
    'Xem lại slide bài giảng bất cứ lúc nào ở tab Slide bài giảng nha!',
    'Làm xong nhớ bấm "Làm lại câu sai" để nhớ siêu lâu!'
  ];

  // --- Lightweight Markdown + Math Renderer ---
  function escapeHtml(str) {
    return String(str).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
  }

  function prettifyTex(t) {
    return t
      .replace(/\\text\{([^}]*)\}/g, '$1')
      .replace(/\\frac\{([^}]*)\}\{([^}]*)\}/g, '($1) / ($2)')
      .replace(/\\times/g, '×')
      .replace(/\\approx/g, '≈')
      .replace(/\\le/g, '≤')
      .replace(/\\ge/g, '≥')
      .replace(/\\ne/g, '≠')
      .replace(/\\to/g, '→')
      .replace(/\\Rightarrow/g, '⇒')
      .replace(/\^\{([^}]*)\}/g, '<sup>$1</sup>')
      .replace(/\^([0-9a-zA-Z])/g, '<sup>$1</sup>')
      .replace(/_\{([^}]*)\}/g, '<sub>$1</sub>')
      .replace(/_([0-9a-zA-Z])/g, '<sub>$1</sub>');
  }

  function renderMathText(s) {
    s = s.replace(/\$\$([\s\S]*?)\$\$/g, (_, m) => `<div class="math-block">${prettifyTex(m)}</div>`);
    s = s.replace(/\$([^$\n]+?)\$/g, (_, m) => `<span class="math">${prettifyTex(m)}</span>`);
    return s;
  }

  function formatInline(s) {
    return s
      .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
      .replace(/\*([^*]+)\*/g, '<em>$1</em>');
  }

  function renderMd(raw) {
    if (!raw) return '';
    const inlineCodes = [];
    let text = raw.replace(/`([^`\n]+)`/g, (_, code) => {
      const idx = inlineCodes.length;
      inlineCodes.push(`<code>${escapeHtml(code)}</code>`);
      return `@@INLINECODE_${idx}@@`;
    });
    text = escapeHtml(text);
    text = renderMathText(text);

    const lines = text.split('\n');
    let out = [];
    let inList = false;
    let i = 0;
    while (i < lines.length) {
      const line = lines[i];
      if (line.trim().startsWith('|') && i + 1 < lines.length && lines[i + 1].trim().match(/^\|[\s:|-]+\|$/)) {
        if (inList) { out.push('</ul>'); inList = false; }
        const headers = line.trim().slice(1, -1).split('|').map(s => s.trim());
        let tbl = '<table class="md-table"><thead><tr>' + headers.map(h => `<th>${formatInline(h)}</th>`).join('') + '</tr></thead><tbody>';
        i += 2;
        while (i < lines.length && lines[i].trim().startsWith('|')) {
          const cells = lines[i].trim().slice(1, -1).split('|').map(s => s.trim());
          tbl += '<tr>' + cells.map(c => `<td>${formatInline(c)}</td>`).join('') + '</tr>';
          i++;
        }
        tbl += '</tbody></table>';
        out.push(tbl);
        continue;
      }
      const h3 = line.match(/^###\s+(.*)/);
      if (h3) {
        if (inList) { out.push('</ul>'); inList = false; }
        out.push(`<h3>${formatInline(h3[1])}</h3>`);
        i++; continue;
      }
      const li = line.match(/^\s*[-*]\s+(.*)/);
      if (li) {
        if (!inList) { out.push('<ul>'); inList = true; }
        out.push(`<li>${formatInline(li[1])}</li>`);
        i++; continue;
      }
      if (inList && line.trim() === '') { out.push('</ul>'); inList = false; i++; continue; }
      if (line.trim() === '') { i++; continue; }
      if (inList) { out.push('</ul>'); inList = false; }
      out.push(`<p>${formatInline(line)}</p>`);
      i++;
    }
    if (inList) out.push('</ul>');
    return out.join('\n').replace(/@@INLINECODE_(\d+)@@/g, (_, idx) => inlineCodes[idx]);
  }

  function diffBadge(diff) {
    if (diff === 'hard') return '<span class="badge badge-hard">Khó</span>';
    if (diff === 'medium') return '<span class="badge badge-medium">Trung bình</span>';
    return '<span class="badge badge-easy">Cơ bản</span>';
  }

  function shuffle(arr) {
    const a = arr.slice();
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  function fmtTime(sec) {
    const m = Math.floor(sec / 60);
    const s = sec % 60;
    return `${String(m).padStart(2, '0')}:${String(s).padStart(2, '0')}`;
  }

  // --- Theme & Tabs ---
  const themeBtn = document.getElementById('themeToggle');
  const savedTheme = localStorage.getItem('ktqt_theme') || 'light';
  document.documentElement.setAttribute('data-theme', savedTheme);
  themeBtn.textContent = savedTheme === 'dark' ? 'Hồng sáng' : 'Hồng tối';
  themeBtn.addEventListener('click', () => {
    const next = document.documentElement.getAttribute('data-theme') === 'dark' ? 'light' : 'dark';
    document.documentElement.setAttribute('data-theme', next);
    localStorage.setItem('ktqt_theme', next);
    themeBtn.textContent = next === 'dark' ? 'Hồng sáng' : 'Hồng tối';
  });

  function switchTab(tabName) {
    document.querySelectorAll('#mainNav .nav-btn').forEach(b => b.classList.toggle('active', b.dataset.tab === tabName));
    document.querySelectorAll('.tab-panel').forEach(p => p.classList.toggle('active', p.id === `tab-${tabName}`));
    if (tabName === 'history') renderHistory();
  }

  document.querySelectorAll('#mainNav .nav-btn').forEach(btn => {
    btn.addEventListener('click', () => switchTab(btn.dataset.tab));
  });

  document.getElementById('heroOpenSlidesBtn').addEventListener('click', () => switchTab('slides'));
  document.getElementById('heroStartMockBtn').addEventListener('click', () => switchTab('mock'));

  // Floating Hello Kitty Mascot
  const floatingKitty = document.getElementById('floatingKitty');
  const kittyBubble = document.getElementById('kittyBubble');
  let quoteIdx = 0;
  let bubbleTimer = null;
  floatingKitty.addEventListener('click', () => {
    kittyBubble.textContent = KITTY_QUOTES[quoteIdx % KITTY_QUOTES.length];
    quoteIdx++;
    kittyBubble.classList.remove('hidden');
    clearTimeout(bubbleTimer);
    bubbleTimer = setTimeout(() => kittyBubble.classList.add('hidden'), 4500);
  });

  // --- History ---
  function saveHistory(entry) {
    const list = JSON.parse(localStorage.getItem(HISTORY_KEY) || '[]');
    list.unshift({ ...entry, date: new Date().toLocaleString('vi-VN') });
    localStorage.setItem(HISTORY_KEY, JSON.stringify(list.slice(0, 50)));
  }

  function renderHistory() {
    const list = JSON.parse(localStorage.getItem(HISTORY_KEY) || '[]');
    const el = document.getElementById('historyList');
    if (!list.length) {
      el.innerHTML = '<p class="muted">Chưa có lịch sử làm bài nào. Hãy bắt đầu một bài Quiz hoặc Đề thi thử!</p>';
      return;
    }
    el.innerHTML = `
      <table class="history-table">
        <thead><tr><th>Thời gian</th><th>Loại bài</th><th>Chi tiết</th><th>Thời lượng</th><th>Điểm (thang 10)</th></tr></thead>
        <tbody>
          ${list.map(h => `
            <tr>
              <td>${h.date}</td>
              <td><strong>${h.type}</strong></td>
              <td>${h.detail}</td>
              <td>${h.duration}</td>
              <td><strong style="color:var(--primary)">${h.score} / 10</strong></td>
            </tr>`).join('')}
        </tbody>
      </table>`;
  }

  document.getElementById('clearHistoryBtn').addEventListener('click', () => {
    if (confirm('Bạn có chắc muốn xóa toàn bộ lịch sử làm bài?')) {
      localStorage.removeItem(HISTORY_KEY);
      renderHistory();
    }
  });

  // =========================================================================
  // TAB 1: QUIZ ENGINE
  // =========================================================================
  const filterSource = document.getElementById('filterSource');
  const filterChapter = document.getElementById('filterChapter');
  const filterDifficulty = document.getElementById('filterDifficulty');
  const filterCount = document.getElementById('filterCount');
  const quizModeSel = document.getElementById('quizMode');

  const cauhoiSets = DATA.cauhoiSets || [];
  const cauhoiQuickSection = document.getElementById('cauhoiQuickSection');
  if (cauhoiSets.length) {
    cauhoiQuickSection.classList.remove('hidden');
    const totalCauhoi = cauhoiSets.reduce((s, x) => s + x.count, 0);
    document.getElementById('cauhoiTotalBadge').textContent = `${totalCauhoi} câu (${cauhoiSets.length} file)`;
    const grid = document.getElementById('cauhoiQuickGrid');
    grid.innerHTML = cauhoiSets.map(s => `
      <div class="cauhoi-card">
        <div>
          <div class="cauhoi-card-top">
            <strong>${escapeHtml(s.chapter)}</strong>
            <span class="badge badge-info">${s.count} câu</span>
          </div>
          <div class="cauhoi-card-title">${escapeHtml(s.title)}</div>
        </div>
        <div class="cauhoi-card-actions">
          <button class="btn btn-primary btn-sm" data-quick-ch="${escapeHtml(s.chapter)}" data-quick-n="20">20 câu</button>
          <button class="btn btn-ghost btn-sm" data-quick-ch="${escapeHtml(s.chapter)}" data-quick-n="all">Đủ ${s.count} câu</button>
        </div>
      </div>`).join('');

    grid.querySelectorAll('[data-quick-ch]').forEach(btn => {
      btn.addEventListener('click', () => {
        const ch = btn.dataset.quickCh;
        const n = btn.dataset.quickN;
        let pool = DATA.quizzes.filter(q => q.source === 'cauhoi' && q.chapter === ch);
        if (n !== 'all') pool = shuffle(pool).slice(0, parseInt(n, 10));
        else if (document.getElementById('shuffleQuestions').checked) pool = shuffle(pool);
        startQuiz(pool);
      });
    });
  }

  function getSourcePool() {
    const src = filterSource.value;
    return DATA.quizzes.filter(q => src === 'all' || q.source === src);
  }

  function rebuildChapterDropdown() {
    const pool = getSourcePool();
    const prev = filterChapter.value;
    const chapters = [...new Set(pool.map(q => q.chapter))].sort((a, b) => {
      const na = parseInt((a.match(/\d+/) || [99])[0], 10);
      const nb = parseInt((b.match(/\d+/) || [99])[0], 10);
      return na - nb || a.localeCompare(b);
    });
    filterChapter.innerHTML = `<option value="all">Tất cả chương (${pool.length} câu)</option>` +
      chapters.map(ch => {
        const cnt = pool.filter(q => q.chapter === ch).length;
        return `<option value="${escapeHtml(ch)}">${escapeHtml(ch)} (${cnt} câu)</option>`;
      }).join('');
    if ([...filterChapter.options].some(o => o.value === prev)) filterChapter.value = prev;

    document.getElementById('quizBankStats').innerHTML = `
      <span class="badge badge-info">Tổng: ${pool.length} câu</span>
      <span class="badge badge-easy">Cơ bản: ${pool.filter(q => q.difficulty === 'easy').length}</span>
      <span class="badge badge-medium">TB: ${pool.filter(q => q.difficulty === 'medium').length}</span>
      <span class="badge badge-hard">Khó: ${pool.filter(q => q.difficulty === 'hard').length}</span>
    `;
  }

  function getFilteredQuizzes() {
    const pool = getSourcePool();
    const ch = filterChapter.value;
    const diff = filterDifficulty.value;
    return pool.filter(q =>
      (ch === 'all' || q.chapter === ch) &&
      (diff === 'all' || q.difficulty === diff)
    );
  }

  function updateMatchingCount() {
    const list = getFilteredQuizzes();
    document.getElementById('matchingCountInfo').textContent = `Tìm thấy ${list.length} câu hỏi phù hợp với bộ lọc.`;
    document.getElementById('startQuizBtn').disabled = list.length === 0;
  }

  filterSource.addEventListener('change', () => { rebuildChapterDropdown(); updateMatchingCount(); });
  [filterChapter, filterDifficulty, filterCount].forEach(el => el.addEventListener('change', updateMatchingCount));
  rebuildChapterDropdown();
  updateMatchingCount();

  let quizState = { questions: [], answers: {}, flagged: new Set(), submitted: false, mode: 'exam', seconds: 0, timerId: null };

  function startQuiz(customQuestions) {
    let pool = customQuestions || getFilteredQuizzes();
    if (!customQuestions) {
      if (document.getElementById('shuffleQuestions').checked) pool = shuffle(pool);
      const cnt = filterCount.value;
      if (cnt !== 'all') pool = pool.slice(0, parseInt(cnt, 10));
    }
    const doShuffleOpt = document.getElementById('shuffleOptions').checked;
    const prepared = pool.map(q => {
      if (!doShuffleOpt) return { ...q };
      const keys = ['A', 'B', 'C', 'D'];
      const entries = shuffle(keys.map(k => ({ orig: k, text: q.options[k] })));
      const newOpts = {};
      let newAns = q.answer;
      entries.forEach((e, idx) => {
        newOpts[keys[idx]] = e.text;
        if (e.orig === q.answer) newAns = keys[idx];
      });
      return { ...q, options: newOpts, answer: newAns };
    });

    clearInterval(quizState.timerId);
    quizState = {
      questions: prepared,
      answers: {},
      flagged: new Set(),
      submitted: false,
      mode: quizModeSel.value,
      seconds: 0,
      timerId: setInterval(() => {
        quizState.seconds++;
        document.getElementById('quizTimer').textContent = fmtTime(quizState.seconds);
      }, 1000)
    };

    cauhoiQuickSection.classList.add('hidden');
    document.getElementById('quizSetup').classList.add('hidden');
    document.getElementById('quizWorkspace').classList.remove('hidden');
    document.getElementById('quizResultBanner').classList.add('hidden');
    document.getElementById('submitQuizBtn').classList.remove('hidden');
    document.getElementById('quizTimer').textContent = '00:00';
    renderQuizQuestions();
    renderQuizNav();
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }

  document.getElementById('startQuizBtn').addEventListener('click', () => startQuiz());
  document.getElementById('quitQuizBtn').addEventListener('click', () => {
    clearInterval(quizState.timerId);
    document.getElementById('quizWorkspace').classList.add('hidden');
    if (cauhoiSets.length) cauhoiQuickSection.classList.remove('hidden');
    document.getElementById('quizSetup').classList.remove('hidden');
  });

  function renderQuizQuestions() {
    const container = document.getElementById('quizQuestionsList');
    container.innerHTML = quizState.questions.map((q, idx) => {
      const userAns = quizState.answers[idx];
      const reveal = quizState.submitted || (quizState.mode === 'practice' && userAns);
      return `
        <div class="card question-card" id="q-card-${idx}">
          <div class="q-head">
            <div class="q-meta-left">
              <strong>Câu ${idx + 1}</strong>
              <span class="badge badge-info">${escapeHtml(q.chapter)}</span>
              ${diffBadge(q.difficulty)}
              ${q.topic ? `<span class="topic-tag">${escapeHtml(q.topic)}</span>` : ''}
            </div>
            <button class="flag-btn ${quizState.flagged.has(idx) ? 'flagged' : ''}" data-flag="${idx}">Đánh dấu</button>
          </div>
          <div class="q-stem">${renderMd(q.question)}</div>
          <div class="options-list">
            ${['A', 'B', 'C', 'D'].map(k => {
              let cls = 'option-item';
              if (reveal) {
                if (k === q.answer) cls += ' correct';
                else if (k === userAns && k !== q.answer) cls += ' wrong';
              } else if (k === userAns) {
                cls += ' selected';
              }
              return `
                <div class="${cls}" data-q="${idx}" data-opt="${k}">
                  <span class="opt-key">${k}.</span>
                  <div>${renderMd(q.options[k])}</div>
                </div>`;
            }).join('')}
          </div>
          ${reveal ? `<div class="explanation-box"><strong>Đáp án đúng: ${q.answer}.</strong> ${renderMd(q.explanation || '')}</div>` : ''}
        </div>`;
    }).join('');

    container.querySelectorAll('.option-item').forEach(el => {
      el.addEventListener('click', () => {
        if (quizState.submitted) return;
        const idx = parseInt(el.dataset.q, 10);
        if (quizState.mode === 'practice' && quizState.answers[idx]) return;
        quizState.answers[idx] = el.dataset.opt;
        renderQuizQuestions();
        renderQuizNav();
      });
    });

    container.querySelectorAll('.flag-btn').forEach(btn => {
      btn.addEventListener('click', () => {
        const idx = parseInt(btn.dataset.flag, 10);
        if (quizState.flagged.has(idx)) quizState.flagged.delete(idx);
        else quizState.flagged.add(idx);
        btn.classList.toggle('flagged');
        renderQuizNav();
      });
    });
  }

  function renderQuizNav() {
    const answeredCount = Object.keys(quizState.answers).length;
    document.getElementById('quizProgressBadge').textContent = `${answeredCount} / ${quizState.questions.length} đã làm`;
    const grid = document.getElementById('quizNavGrid');
    grid.innerHTML = quizState.questions.map((q, idx) => {
      const userAns = quizState.answers[idx];
      let cls = 'nav-cell';
      if (quizState.submitted || (quizState.mode === 'practice' && userAns)) {
        if (userAns === q.answer) cls += ' correct';
        else if (userAns) cls += ' wrong';
      } else if (userAns) {
        cls += ' answered';
      }
      if (quizState.flagged.has(idx)) cls += ' flagged';
      return `<button class="${cls}" data-jump="${idx}">${idx + 1}</button>`;
    }).join('');

    grid.querySelectorAll('.nav-cell').forEach(b => {
      b.addEventListener('click', () => {
        document.getElementById(`q-card-${b.dataset.jump}`).scrollIntoView({ behavior: 'smooth', block: 'center' });
      });
    });
  }

  document.getElementById('submitQuizBtn').addEventListener('click', () => {
    const unanswered = quizState.questions.length - Object.keys(quizState.answers).length;
    if (unanswered > 0 && !confirm(`Bạn còn ${unanswered} câu chưa trả lời. Vẫn muốn nộp bài?`)) return;
    clearInterval(quizState.timerId);
    quizState.submitted = true;
    document.getElementById('submitQuizBtn').classList.add('hidden');

    let correct = 0;
    const wrongList = [];
    const byDiff = { easy: [0, 0], medium: [0, 0], hard: [0, 0] };
    quizState.questions.forEach((q, idx) => {
      byDiff[q.difficulty][1]++;
      if (quizState.answers[idx] === q.answer) {
        correct++;
        byDiff[q.difficulty][0]++;
      } else {
        wrongList.push(q);
      }
    });

    const total = quizState.questions.length;
    const score10 = ((correct / total) * 10).toFixed(2);
    saveHistory({
      type: 'Quiz KTQT',
      detail: `${filterChapter.value === 'all' ? 'Tổng hợp' : filterChapter.value} (${correct}/${total} câu đúng)`,
      duration: fmtTime(quizState.seconds),
      score: score10
    });

    const banner = document.getElementById('quizResultBanner');
    banner.classList.remove('hidden');
    banner.innerHTML = `
      <div class="score-hero">
        <div style="display:flex;align-items:center;gap:14px">
          <img src="logo.svg" alt="Kitty" style="width:54px;height:54px" />
          <div>
            <div class="score-big">${score10} / 10</div>
            <div class="score-sub">Đúng <strong>${correct}/${total}</strong> câu • Thời gian: <strong>${fmtTime(quizState.seconds)}</strong></div>
          </div>
        </div>
        <div class="quiz-actions">
          ${wrongList.length ? `<button id="retryWrongBtn" class="btn btn-primary">Làm lại ${wrongList.length} câu sai</button>` : '<span class="badge badge-easy">Tuyệt đối 10/10!</span>'}
          <button id="retakeQuizBtn" class="btn btn-ghost">Làm đề mới</button>
        </div>
      </div>
      <div class="breakdown-grid">
        <div class="mini-stat"><strong>${byDiff.easy[0]}/${byDiff.easy[1]}</strong><span>Cơ bản</span></div>
        <div class="mini-stat"><strong>${byDiff.medium[0]}/${byDiff.medium[1]}</strong><span>Trung bình</span></div>
        <div class="mini-stat"><strong>${byDiff.hard[0]}/${byDiff.hard[1]}</strong><span>Khó</span></div>
      </div>`;

    const retryBtn = document.getElementById('retryWrongBtn');
    if (retryBtn) retryBtn.addEventListener('click', () => startQuiz(wrongList));
    document.getElementById('retakeQuizBtn').addEventListener('click', () => {
      document.getElementById('quizWorkspace').classList.add('hidden');
      if (cauhoiSets.length) cauhoiQuickSection.classList.remove('hidden');
      document.getElementById('quizSetup').classList.remove('hidden');
    });

    renderQuizQuestions();
    renderQuizNav();
    window.scrollTo({ top: 0, behavior: 'smooth' });
  });

  // =========================================================================
  // TAB 2: LECTURE SLIDES PREVIEW GALLERY & VIEWER (Desktop + Mobile PDF.js)
  // =========================================================================
  const slides = DATA.slides || [];
  const slidesPreviewGrid = document.getElementById('slidesPreviewGrid');
  document.getElementById('slidesCountBadge').textContent = `${slides.length} slide`;

  let pdfState = { doc: null, page: 1, total: 1, rendering: false };

  async function renderPdfPage(pageNum) {
    if (!pdfState.doc || pdfState.rendering) return;
    pdfState.rendering = true;
    try {
      const page = await pdfState.doc.getPage(pageNum);
      const canvas = document.getElementById('pdfCanvas');
      if (!canvas) return;
      const wrap = document.getElementById('pdfCanvasWrap');
      const availWidth = Math.max(280, (wrap ? wrap.clientWidth : 800) - 24);
      const baseVp = page.getViewport({ scale: 1 });
      const dpr = Math.min(window.devicePixelRatio || 1, 2);
      const scale = Math.min(availWidth / baseVp.width, 2.0);
      const vp = page.getViewport({ scale: scale * dpr });
      canvas.width = vp.width;
      canvas.height = vp.height;
      canvas.style.width = `${vp.width / dpr}px`;
      canvas.style.height = `${vp.height / dpr}px`;
      const ctx = canvas.getContext('2d');
      await page.render({ canvasContext: ctx, viewport: vp }).promise;
      pdfState.page = pageNum;
      const pInfo = document.getElementById('pdfPageInfo');
      if (pInfo) pInfo.textContent = `Trang ${pageNum} / ${pdfState.total}`;
      const prevBtn = document.getElementById('pdfPrevBtn');
      const nextBtn = document.getElementById('pdfNextBtn');
      if (prevBtn) prevBtn.disabled = pageNum <= 1;
      if (nextBtn) nextBtn.disabled = pageNum >= pdfState.total;
    } finally {
      pdfState.rendering = false;
    }
  }

  async function openSlide(index, shouldScroll = false) {
    const s = slides[index];
    if (!s) return;
    slidesPreviewGrid.querySelectorAll('.slide-preview-card').forEach((card, idx) => {
      card.classList.toggle('active', idx === index);
    });
    document.getElementById('currentSlideTitle').textContent = s.title;
    const pagesTxt = s.pageCount ? ` • ${s.pageCount} trang` : '';
    document.getElementById('currentSlideMeta').textContent = `${s.ext.toUpperCase()}${pagesTxt} • ${s.sizeLabel}`;

    const fsBtn = document.getElementById('fullscreenSlideBtn');
    const newTabBtn = document.getElementById('openSlideNewTab');
    const dlBtn = document.getElementById('downloadSlideBtn');
    newTabBtn.href = s.url;
    dlBtn.href = s.url;
    fsBtn.classList.remove('hidden');
    newTabBtn.classList.remove('hidden');
    dlBtn.classList.remove('hidden');

    const wrap = document.getElementById('slideViewerContainer');
    const ext = s.ext.toLowerCase();
    if (['png', 'jpg', 'jpeg', 'webp'].includes(ext)) {
      wrap.innerHTML = `<div style="height:100%;overflow:auto;display:flex;justify-content:center;padding:12px"><img src="${s.url}" alt="${escapeHtml(s.title)}" style="max-width:100%;height:auto;object-fit:contain" /></div>`;
    } else if (ext === 'pdf' && window.pdfjsLib) {
      window.pdfjsLib.GlobalWorkerOptions.workerSrc = 'https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js';
      wrap.innerHTML = `
        <div class="pdf-viewer-shell">
          <div class="pdf-toolbar">
            <button class="btn btn-ghost btn-sm" id="pdfPrevBtn" disabled>← Trước</button>
            <span class="pdf-page-info" id="pdfPageInfo">Đang tải PDF...</span>
            <button class="btn btn-ghost btn-sm" id="pdfNextBtn" disabled>Sau →</button>
          </div>
          <div class="pdf-canvas-wrap" id="pdfCanvasWrap">
            <canvas id="pdfCanvas"></canvas>
          </div>
        </div>`;
      try {
        const doc = await window.pdfjsLib.getDocument(s.url).promise;
        pdfState = { doc, page: 1, total: doc.numPages, rendering: false };
        document.getElementById('pdfPrevBtn').addEventListener('click', () => { if (pdfState.page > 1) renderPdfPage(pdfState.page - 1); });
        document.getElementById('pdfNextBtn').addEventListener('click', () => { if (pdfState.page < pdfState.total) renderPdfPage(pdfState.page + 1); });
        await renderPdfPage(1);
      } catch (err) {
        wrap.innerHTML = `<iframe src="${s.url}" title="${escapeHtml(s.title)}" allowfullscreen></iframe>`;
      }
    } else {
      wrap.innerHTML = `<iframe src="${s.url}" title="${escapeHtml(s.title)}" allowfullscreen></iframe>`;
    }
    if (shouldScroll) {
      document.getElementById('slideViewerCard').scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
  }

  window.addEventListener('resize', () => {
    if (pdfState.doc && document.getElementById('pdfCanvas')) renderPdfPage(pdfState.page);
  });

  document.getElementById('fullscreenSlideBtn').addEventListener('click', () => {
    const wrap = document.getElementById('slideViewerContainer');
    if (wrap.requestFullscreen) wrap.requestFullscreen();
  });

  if (slides.length) {
    slidesPreviewGrid.innerHTML = slides.map((s, i) => {
      let thumbHtml = '';
      if (s.thumbUrl) {
        thumbHtml = `<img class="slide-thumb-img" src="${s.thumbUrl}" alt="${escapeHtml(s.title)}" loading="lazy" />`;
      } else {
        const heads = (s.previewHeadings || []).map(h => `<li>${escapeHtml(h)}</li>`).join('');
        thumbHtml = `
          <div class="slide-mini-canvas">
            <div>
              <div class="slide-mini-header">
                <span class="slide-mini-chip">KTQT Slide</span>
                <span style="font-size:11px;font-weight:700;color:#db2777">${s.ext.toUpperCase()}</span>
              </div>
              <div class="slide-mini-title">${escapeHtml(s.title)}</div>
              ${heads ? `<ul class="slide-mini-list">${heads}</ul>` : '<p style="font-size:12px;color:#9d4d72;margin:6px 0 0">Nhấn để mở trình chiếu bài giảng</p>'}
            </div>
          </div>`;
      }
      const badgeTxt = s.pageCount ? `${s.pageCount} trang` : s.ext.toUpperCase();
      return `
        <button class="slide-preview-card" data-slide-idx="${i}">
          <div class="slide-thumb-box">
            ${thumbHtml}
            <span class="slide-thumb-badge">${badgeTxt}</span>
          </div>
          <div class="slide-card-footer">
            <div>
              <div class="slide-card-name">${escapeHtml(s.title)}</div>
              <div class="slide-card-meta">${s.ext.toUpperCase()} • ${s.sizeLabel}</div>
            </div>
            <span class="badge badge-info">Xem</span>
          </div>
        </button>`;
    }).join('');

    slidesPreviewGrid.querySelectorAll('.slide-preview-card').forEach(card => {
      card.addEventListener('click', () => openSlide(parseInt(card.dataset.slideIdx, 10), true));
    });
    openSlide(0, false);
  } else {
    slidesPreviewGrid.innerHTML = '<p class="muted">Chưa có file slide nào trong thư mục <code>KTQT/slides/</code>.</p>';
  }

  // =========================================================================
  // TAB 3: FINAL MOCK EXAM (90 MIN)
  // =========================================================================
  let mockState = { answers: {}, essayTexts: {}, essayScores: {}, submitted: false, remaining: 5400, timerId: null };

  function startMockExam() {
    clearInterval(mockState.timerId);
    mockState = {
      answers: {},
      essayTexts: {},
      essayScores: {},
      submitted: false,
      remaining: DATA.mockExam.durationMinutes * 60,
      timerId: setInterval(() => {
        mockState.remaining--;
        const tEl = document.getElementById('mockTimer');
        tEl.textContent = fmtTime(Math.max(0, mockState.remaining));
        tEl.classList.toggle('danger', mockState.remaining <= 300);
        if (mockState.remaining <= 0) submitMockExam(true);
      }, 1000)
    };
    document.getElementById('mockIntro').classList.add('hidden');
    document.getElementById('mockWorkspace').classList.remove('hidden');
    document.getElementById('mockScoreCard').classList.add('hidden');
    document.getElementById('submitMockBtn').classList.remove('hidden');
    renderMockExam();
  }

  document.getElementById('startMockBtn').addEventListener('click', startMockExam);
  document.getElementById('resetMockBtn').addEventListener('click', startMockExam);

  function renderMockExam() {
    const body = document.getElementById('mockBody');
    const mcqsHtml = DATA.mockExam.mcqs.map((q, idx) => {
      const userAns = mockState.answers[idx];
      return `
        <div class="card question-card">
          <div class="q-head"><strong>Phần I – Câu ${q.id} (${q.points.toFixed(2)} đ)</strong></div>
          <div class="q-stem">${renderMd(q.question)}</div>
          <div class="options-list">
            ${['A', 'B', 'C', 'D'].map(k => {
              let cls = 'option-item';
              if (mockState.submitted) {
                if (k === q.answer) cls += ' correct';
                else if (k === userAns && k !== q.answer) cls += ' wrong';
              } else if (k === userAns) cls += ' selected';
              return `<div class="${cls}" data-mq="${idx}" data-mopt="${k}"><span class="opt-key">${k}.</span><div>${renderMd(q.options[k])}</div></div>`;
            }).join('')}
          </div>
          ${mockState.submitted ? `<div class="explanation-box"><strong>Đáp án đúng: ${q.answer}.</strong> ${renderMd(q.explanation || '')}</div>` : ''}
        </div>`;
    }).join('');

    const essaysHtml = DATA.mockExam.essays.map((e, idx) => {
      const val = mockState.essayScores[idx] ?? 0;
      return `
        <div class="card">
          <div class="q-head"><strong>Phần II – ${e.title}</strong><span class="badge badge-info">Tối đa ${e.points} điểm</span></div>
          <div class="q-stem">${renderMd(e.prompt)}</div>
          <textarea data-me="${idx}" placeholder="Nhập bài làm tự luận / các bước tính toán tại đây..." ${mockState.submitted ? 'readonly' : ''}>${escapeHtml(mockState.essayTexts[idx] || '')}</textarea>
          ${mockState.submitted ? `
            <div class="essay-guide">
              <strong>Hướng dẫn giải & biểu điểm:</strong>
              ${renderMd(e.guide)}
              <div class="self-grade-row">
                <label><strong>Tự chấm câu này:</strong></label>
                <input type="range" min="0" max="${e.points}" step="0.25" value="${val}" data-mscore="${idx}" />
                <strong id="mscore-val-${idx}">${val} / ${e.points} điểm</strong>
              </div>
            </div>` : ''}
        </div>`;
    }).join('');

    body.innerHTML = `<h2 style="margin:12px 0">PHẦN I: TRẮC NGHIỆM (4,0 điểm)</h2>${mcqsHtml}<h2 style="margin:20px 0 12px">PHẦN II: TỰ LUẬN & BÀI TẬP TÍNH TOÁN (6,0 điểm)</h2>${essaysHtml}`;

    body.querySelectorAll('[data-mq]').forEach(el => {
      el.addEventListener('click', () => {
        if (mockState.submitted) return;
        mockState.answers[parseInt(el.dataset.mq, 10)] = el.dataset.mopt;
        renderMockExam();
      });
    });
    body.querySelectorAll('[data-me]').forEach(ta => {
      ta.addEventListener('input', () => { mockState.essayTexts[parseInt(ta.dataset.me, 10)] = ta.value; });
    });
    body.querySelectorAll('[data-mscore]').forEach(rng => {
      rng.addEventListener('input', () => {
        const idx = parseInt(rng.dataset.mscore, 10);
        mockState.essayScores[idx] = parseFloat(rng.value);
        document.getElementById(`mscore-val-${idx}`).textContent = `${rng.value} / ${DATA.mockExam.essays[idx].points} điểm`;
        updateMockScoreBanner();
      });
    });
  }

  function updateMockScoreBanner(save = false) {
    let mcqCorrect = 0;
    let mcqScore = 0;
    DATA.mockExam.mcqs.forEach((q, idx) => {
      if (mockState.answers[idx] === q.answer) { mcqCorrect++; mcqScore += q.points; }
    });
    const essayScore = Object.values(mockState.essayScores).reduce((a, b) => a + b, 0);
    const total = (mcqScore + essayScore).toFixed(2);
    const usedSec = DATA.mockExam.durationMinutes * 60 - Math.max(0, mockState.remaining);

    const card = document.getElementById('mockScoreCard');
    card.classList.remove('hidden');
    card.innerHTML = `
      <div class="score-hero">
        <div style="display:flex;align-items:center;gap:14px">
          <img src="logo.svg" alt="Kitty" style="width:54px;height:54px" />
          <div>
            <div class="score-big">${total} / 10,00</div>
            <div class="score-sub">Trắc nghiệm: <strong>${mcqScore.toFixed(2)}/4,00</strong> (${mcqCorrect}/${DATA.mockExam.mcqs.length} câu) • Tự luận tự chấm: <strong>${essayScore.toFixed(2)}/6,00</strong></div>
          </div>
        </div>
        <button id="saveMockScoreBtn" class="btn btn-success">Lưu điểm vào Lịch sử</button>
      </div>
      <p class="muted" style="margin:0">Kéo thanh tự chấm ở từng câu Phần II bên dưới để cập nhật tổng điểm cuối cùng.</p>`;
    document.getElementById('saveMockScoreBtn').addEventListener('click', () => {
      saveHistory({
        type: 'Thi thử 90p KTQT',
        detail: `TN: ${mcqScore.toFixed(2)}/4 + TL: ${essayScore.toFixed(2)}/6`,
        duration: fmtTime(usedSec),
        score: total
      });
      alert(`Đã lưu kết quả ${total} / 10 vào Lịch sử!`);
    });
    if (save) {
      saveHistory({
        type: 'Thi thử 90p KTQT',
        detail: `TN: ${mcqScore.toFixed(2)}/4 (chưa tự chấm TL)`,
        duration: fmtTime(usedSec),
        score: total
      });
    }
  }

  function submitMockExam(auto = false) {
    if (!auto && !confirm('Xác nhận nộp bài thi thử?')) return;
    clearInterval(mockState.timerId);
    mockState.submitted = true;
    document.getElementById('submitMockBtn').classList.add('hidden');
    renderMockExam();
    updateMockScoreBanner(true);
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }
  document.getElementById('submitMockBtn').addEventListener('click', () => submitMockExam(false));

  // =========================================================================
  // TAB 4: ESSAY PRACTICE
  // =========================================================================
  const essayChapters = [...new Set(DATA.essays.map(e => e.chapter))];
  const essayChFilter = document.getElementById('essayChapterFilter');
  const essayDiffFilter = document.getElementById('essayDiffFilter');
  const essaySelfScores = {};

  essayChFilter.innerHTML = `<option value="all">Tất cả (${DATA.essays.length} câu tự luận)</option>` +
    essayChapters.map(ch => `<option value="${escapeHtml(ch)}">${escapeHtml(ch)}</option>`).join('');

  function renderEssays() {
    const ch = essayChFilter.value;
    const diff = essayDiffFilter.value;
    const list = DATA.essays.filter(e =>
      (ch === 'all' || e.chapter === ch) &&
      (diff === 'all' || e.difficulty === diff)
    );
    document.getElementById('essayCountInfo').textContent = `Hiển thị ${list.length} câu hỏi tự luận.`;
    updateEssayTotal(list);

    const container = document.getElementById('essayList');
    container.innerHTML = list.map(e => {
      const curScore = essaySelfScores[e.id] ?? 0;
      return `
        <div class="card">
          <div class="q-head">
            <div class="q-meta-left">
              <strong>${escapeHtml(e.title)}</strong>
              <span class="badge badge-info">${escapeHtml(e.chapter)}</span>
              ${diffBadge(e.difficulty)}
            </div>
            <span class="muted">Thang: ${e.points} điểm</span>
          </div>
          <div class="q-stem">${renderMd(e.prompt)}</div>
          <textarea placeholder="Viết lời giải / công thức tính của bạn trước khi xem đáp án..."></textarea>
          <div style="margin-top:10px">
            <button class="btn btn-ghost btn-sm" data-toggle-guide="${e.id}">Xem hướng dẫn giải & Tự chấm điểm</button>
          </div>
          <div class="essay-guide hidden" id="guide-${e.id}">
            <strong>Hướng dẫn trả lời:</strong>
            ${renderMd(e.guide)}
            <div class="self-grade-row">
              <label><strong>Tự chấm điểm:</strong></label>
              <input type="range" min="0" max="${e.points}" step="0.25" value="${curScore}" data-escore="${e.id}" data-emax="${e.points}" />
              <strong id="escore-val-${e.id}">${curScore} / ${e.points}</strong>
            </div>
          </div>
        </div>`;
    }).join('');

    container.querySelectorAll('[data-toggle-guide]').forEach(btn => {
      btn.addEventListener('click', () => {
        document.getElementById(`guide-${btn.dataset.toggleGuide}`).classList.toggle('hidden');
      });
    });

    container.querySelectorAll('[data-escore]').forEach(rng => {
      rng.addEventListener('input', () => {
        const id = parseInt(rng.dataset.escore, 10);
        essaySelfScores[id] = parseFloat(rng.value);
        document.getElementById(`escore-val-${id}`).textContent = `${rng.value} / ${rng.dataset.emax}`;
        updateEssayTotal(list);
      });
    });
  }

  function updateEssayTotal(list) {
    const earned = list.reduce((s, e) => s + (essaySelfScores[e.id] || 0), 0);
    const maxPts = list.reduce((s, e) => s + e.points, 0);
    document.getElementById('essaySelfScoreSummary').textContent = `Điểm tự chấm: ${earned.toFixed(2)} / ${maxPts.toFixed(2)}`;
  }

  essayChFilter.addEventListener('change', renderEssays);
  essayDiffFilter.addEventListener('change', renderEssays);
  renderEssays();

  // =========================================================================
  // TAB 5: OUTLINE
  // =========================================================================
  const outlineSearch = document.getElementById('outlineSearch');
  function renderOutline(keyword = '') {
    const kw = keyword.trim().toLowerCase();
    const list = DATA.outline.filter(ch =>
      !kw || ch.title.toLowerCase().includes(kw) || ch.content.toLowerCase().includes(kw)
    );
    document.getElementById('outlineList').innerHTML = list.map((ch, i) => `
      <details class="card outline-chapter" ${kw || i === 0 ? 'open' : ''}>
        <summary>${escapeHtml(ch.title)}</summary>
        <div class="outline-content">${renderMd(ch.content)}</div>
      </details>
    `).join('') || '<div class="card muted">Không tìm thấy nội dung khớp từ khóa.</div>';
  }
  outlineSearch.addEventListener('input', () => renderOutline(outlineSearch.value));
  renderOutline();
})();
