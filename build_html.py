import json
import os

with open('questions.json', 'r', encoding='utf-8') as f:
    questions_data = json.load(f)

quiz_json_str = json.dumps(questions_data, ensure_ascii=False, indent=2)

html_template = '''<!DOCTYPE html>
<html lang="vi" data-theme="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover" />
  <title>Ôn Thi Trắc Nghiệm Tin Học ĐHKS - 79 Câu Hỏi Chuẩn</title>
  <meta name="description" content="Trang web ôn thi trắc nghiệm Tin học cơ bản ĐHKS với 79 câu hỏi phân loại theo 6 Module chuẩn, tương thích hoàn hảo cho cả máy tính và điện thoại di động." />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800&family=Plus+Jakarta+Sans:wght@400;500;600;700&family=JetBrains+Mono:wght@500;700&display=swap" rel="stylesheet" />
  
  <style>
    /* =========================================================
       CSS VARIABLES & THEMES
       ========================================================= */
    :root {
      --font-main: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
      --font-display: 'Outfit', sans-serif;
      --font-mono: 'JetBrains Mono', monospace;

      /* Dark Theme (Default) */
      --bg-body: #0a0e1a;
      --bg-body-gradient: radial-gradient(circle at 15% 15%, #18223c 0%, #0a0e1a 50%, #06080e 100%);
      --bg-surface: rgba(18, 26, 46, 0.85);
      --bg-surface-elevated: rgba(28, 38, 66, 0.95);
      --bg-surface-glass: rgba(255, 255, 255, 0.05);
      --bg-surface-glass-hover: rgba(255, 255, 255, 0.09);
      --border-subtle: rgba(255, 255, 255, 0.1);
      --border-focus: rgba(99, 102, 241, 0.6);
      
      --text-primary: #f1f5f9;
      --text-secondary: #94a3b8;
      --text-muted: #64748b;
      --text-inverse: #0f172a;

      --accent-primary: #6366f1;
      --accent-primary-hover: #4f46e5;
      --accent-primary-glow: rgba(99, 102, 241, 0.35);
      --accent-cyan: #06b6d4;
      --accent-cyan-glow: rgba(6, 182, 212, 0.3);

      --color-correct: #10b981;
      --color-correct-glow: rgba(16, 185, 129, 0.35);
      --color-correct-bg: rgba(16, 185, 129, 0.15);
      --color-correct-border: #10b981;

      --color-wrong: #f43f5e;
      --color-wrong-glow: rgba(244, 63, 94, 0.35);
      --color-wrong-bg: rgba(244, 63, 94, 0.15);
      --color-wrong-border: #f43f5e;

      --color-bookmark: #f59e0b;
      --color-bookmark-bg: rgba(245, 158, 11, 0.18);

      --radius-sm: 8px;
      --radius-md: 14px;
      --radius-lg: 20px;
      --radius-full: 9999px;

      --shadow-card: 0 10px 30px -5px rgba(0, 0, 0, 0.4), 0 0 0 1px var(--border-subtle);
      --shadow-glow: 0 0 25px var(--accent-primary-glow);
      --transition-smooth: all 0.22s cubic-bezier(0.4, 0, 0.2, 1);
    }

    [data-theme="light"] {
      --bg-body: #f8fafc;
      --bg-body-gradient: radial-gradient(circle at 15% 15%, #eef2ff 0%, #f8fafc 60%, #f1f5f9 100%);
      --bg-surface: rgba(255, 255, 255, 0.92);
      --bg-surface-elevated: rgba(255, 255, 255, 0.98);
      --bg-surface-glass: rgba(0, 0, 0, 0.04);
      --bg-surface-glass-hover: rgba(0, 0, 0, 0.07);
      --border-subtle: rgba(0, 0, 0, 0.1);
      --border-focus: rgba(99, 102, 241, 0.7);

      --text-primary: #0f172a;
      --text-secondary: #475569;
      --text-muted: #94a3b8;
      --text-inverse: #ffffff;

      --accent-primary: #4f46e5;
      --accent-primary-hover: #4338ca;
      --accent-primary-glow: rgba(79, 70, 229, 0.2);
      --accent-cyan: #0284c7;

      --color-correct: #059669;
      --color-correct-glow: rgba(5, 150, 105, 0.25);
      --color-correct-bg: rgba(5, 150, 105, 0.12);
      --color-correct-border: #059669;

      --color-wrong: #e11d48;
      --color-wrong-glow: rgba(225, 29, 72, 0.25);
      --color-wrong-bg: rgba(225, 29, 72, 0.12);
      --color-wrong-border: #e11d48;

      --shadow-card: 0 10px 30px -5px rgba(0, 0, 0, 0.08), 0 0 0 1px var(--border-subtle);
    }

    /* =========================================================
       GLOBAL RESET & BASE STYLES
       ========================================================= */
    *, *::before, *::after {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
      -webkit-tap-highlight-color: transparent;
      touch-action: manipulation;
    }

    body {
      font-family: var(--font-main);
      background: var(--bg-body);
      background-image: var(--bg-body-gradient);
      background-attachment: fixed;
      color: var(--text-primary);
      min-height: 100vh;
      line-height: 1.6;
      -webkit-font-smoothing: antialiased;
      overflow-x: hidden;
      transition: background 0.3s ease, color 0.3s ease;
      padding-bottom: max(20px, env(safe-area-inset-bottom));
    }

    /* Ambient background glowing circles */
    .ambient-glow {
      position: fixed;
      width: 450px;
      height: 450px;
      border-radius: 50%;
      pointer-events: none;
      filter: blur(120px);
      z-index: 0;
      opacity: 0.25;
      transition: opacity 0.5s;
    }
    .glow-1 { top: -150px; left: -150px; background: var(--accent-primary); }
    .glow-2 { bottom: -150px; right: -150px; background: var(--accent-cyan); }

    /* Layout Container */
    .app-container {
      position: relative;
      z-index: 1;
      max-width: 1360px;
      margin: 0 auto;
      padding: 12px 16px 80px;
      display: flex;
      flex-direction: column;
      gap: 16px;
    }

    /* =========================================================
       HEADER & NAVIGATION BAR
       ========================================================= */
    .header {
      background: var(--bg-surface);
      backdrop-filter: blur(16px);
      -webkit-backdrop-filter: blur(16px);
      border: 1px solid var(--border-subtle);
      border-radius: var(--radius-lg);
      padding: 12px 18px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      box-shadow: var(--shadow-card);
      position: sticky;
      top: 8px;
      z-index: 100;
    }

    .brand-section {
      display: flex;
      align-items: center;
      gap: 10px;
      min-width: 0;
    }
    .brand-logo {
      width: 38px;
      height: 38px;
      border-radius: var(--radius-md);
      background: linear-gradient(135deg, var(--accent-primary), var(--accent-cyan));
      display: flex;
      align-items: center;
      justify-content: center;
      color: white;
      box-shadow: 0 4px 12px var(--accent-primary-glow);
      flex-shrink: 0;
    }
    .brand-logo svg {
      width: 20px;
      height: 20px;
    }
    .brand-text {
      min-width: 0;
    }
    .brand-text h1 {
      font-family: var(--font-display);
      font-size: 1.1rem;
      font-weight: 700;
      letter-spacing: -0.02em;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
      background: linear-gradient(90deg, var(--text-primary), var(--accent-cyan));
      -webkit-background-clip: text;
      -webkit-text-fill-color: transparent;
    }
    .brand-text p {
      font-size: 0.72rem;
      color: var(--text-secondary);
      font-weight: 500;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .header-actions {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-shrink: 0;
    }

    /* Streak Flame Indicator */
    .streak-badge {
      display: flex;
      align-items: center;
      gap: 4px;
      padding: 5px 10px;
      background: rgba(245, 158, 11, 0.15);
      border: 1px solid rgba(245, 158, 11, 0.3);
      border-radius: var(--radius-full);
      font-family: var(--font-display);
      font-size: 0.8rem;
      font-weight: 700;
      color: #f59e0b;
      transition: var(--transition-smooth);
    }
    .streak-badge.fire {
      animation: pulseFire 1s infinite alternate;
    }
    @keyframes pulseFire {
      0% { transform: scale(1); box-shadow: 0 0 0 rgba(245, 158, 11, 0); }
      100% { transform: scale(1.06); box-shadow: 0 0 12px rgba(245, 158, 11, 0.5); }
    }

    /* Timer in Header */
    .timer-display {
      display: none;
      align-items: center;
      gap: 6px;
      padding: 5px 12px;
      background: var(--bg-surface-elevated);
      border: 1px solid var(--border-subtle);
      border-radius: var(--radius-full);
      font-family: var(--font-mono);
      font-size: 0.85rem;
      font-weight: 700;
      color: var(--accent-cyan);
    }
    .timer-display.active {
      display: flex;
    }
    .timer-display.warning {
      color: var(--color-wrong);
      border-color: var(--color-wrong);
      animation: pulseWarning 1s infinite alternate;
    }
    @keyframes pulseWarning {
      0% { transform: scale(1); }
      100% { transform: scale(1.04); }
    }

    /* Icon Buttons */
    .icon-btn {
      width: 36px;
      height: 36px;
      border-radius: var(--radius-md);
      border: 1px solid var(--border-subtle);
      background: var(--bg-surface-glass);
      color: var(--text-secondary);
      display: inline-flex;
      align-items: center;
      justify-content: center;
      cursor: pointer;
      transition: var(--transition-smooth);
      flex-shrink: 0;
    }
    .icon-btn:hover, .icon-btn:active {
      background: var(--bg-surface-glass-hover);
      color: var(--text-primary);
      border-color: var(--border-focus);
    }
    .icon-btn svg {
      width: 17px;
      height: 17px;
    }

    /* =========================================================
       CONTROL PANEL (TABS, MODULES, SEARCH & STATS)
       ========================================================= */
    .control-panel {
      background: var(--bg-surface);
      backdrop-filter: blur(16px);
      -webkit-backdrop-filter: blur(16px);
      border: 1px solid var(--border-subtle);
      border-radius: var(--radius-lg);
      padding: 14px 16px;
      display: flex;
      flex-direction: column;
      gap: 12px;
      box-shadow: var(--shadow-card);
    }

    .control-top-row {
      display: flex;
      align-items: center;
      justify-content: space-between;
      flex-wrap: wrap;
      gap: 10px;
    }

    /* Mode Switcher Tabs */
    .mode-tabs {
      display: flex;
      background: var(--bg-surface-glass);
      padding: 3px;
      border-radius: var(--radius-full);
      border: 1px solid var(--border-subtle);
      gap: 3px;
      width: auto;
    }
    .mode-tab {
      padding: 7px 14px;
      border-radius: var(--radius-full);
      border: none;
      background: transparent;
      color: var(--text-secondary);
      font-family: var(--font-main);
      font-size: 0.8rem;
      font-weight: 600;
      cursor: pointer;
      display: flex;
      align-items: center;
      gap: 6px;
      transition: var(--transition-smooth);
      white-space: nowrap;
    }
    .mode-tab.active {
      background: var(--accent-primary);
      color: white;
      box-shadow: 0 4px 10px var(--accent-primary-glow);
    }
    .mode-tab svg {
      width: 15px;
      height: 15px;
    }

    .quick-tools {
      display: flex;
      align-items: center;
      gap: 6px;
      flex-wrap: wrap;
    }

    .tool-btn {
      padding: 7px 12px;
      border-radius: var(--radius-md);
      border: 1px solid var(--border-subtle);
      background: var(--bg-surface-glass);
      color: var(--text-secondary);
      font-size: 0.8rem;
      font-weight: 600;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      gap: 5px;
      transition: var(--transition-smooth);
      white-space: nowrap;
    }
    .tool-btn:hover, .tool-btn:active {
      background: var(--bg-surface-glass-hover);
      color: var(--text-primary);
      border-color: var(--border-focus);
    }
    .tool-btn svg {
      width: 14px;
      height: 14px;
    }

    /* Module Filter Chips Carousel */
    .module-scroll-wrapper {
      display: flex;
      align-items: center;
      gap: 8px;
      overflow-x: auto;
      padding: 2px 0 6px;
      -webkit-overflow-scrolling: touch;
      scrollbar-width: none;
    }
    .module-scroll-wrapper::-webkit-scrollbar {
      display: none;
    }
    .module-chip {
      flex-shrink: 0;
      padding: 6px 12px;
      border-radius: var(--radius-full);
      border: 1px solid var(--border-subtle);
      background: var(--bg-surface-glass);
      color: var(--text-secondary);
      font-size: 0.78rem;
      font-weight: 600;
      cursor: pointer;
      transition: var(--transition-smooth);
      white-space: nowrap;
    }
    .module-chip.active {
      background: linear-gradient(135deg, rgba(99, 102, 241, 0.25), rgba(6, 182, 212, 0.25));
      border-color: var(--accent-cyan);
      color: var(--text-primary);
      font-weight: 700;
    }
    .module-chip .badge {
      display: inline-block;
      margin-left: 4px;
      padding: 1px 5px;
      border-radius: 8px;
      background: rgba(255, 255, 255, 0.1);
      font-size: 0.7rem;
    }

    /* Progress and Stats Bar */
    .stats-progress-bar {
      display: flex;
      flex-direction: column;
      gap: 8px;
      padding-top: 6px;
      border-top: 1px solid var(--border-subtle);
    }
    .progress-track {
      height: 6px;
      background: rgba(255, 255, 255, 0.08);
      border-radius: var(--radius-full);
      overflow: hidden;
      position: relative;
    }
    .progress-fill {
      height: 100%;
      width: 0%;
      background: linear-gradient(90deg, var(--accent-primary), var(--accent-cyan), var(--color-correct));
      border-radius: var(--radius-full);
      transition: width 0.35s ease;
    }
    .stats-pills {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      font-size: 0.78rem;
      font-weight: 600;
      flex-wrap: wrap;
    }
    .stat-pill {
      display: flex;
      align-items: center;
      gap: 3px;
    }
    .stat-pill.correct { color: var(--color-correct); }
    .stat-pill.wrong { color: var(--color-wrong); }
    .stat-pill.total { color: var(--accent-cyan); }

    /* =========================================================
       MAIN WORKSPACE (QUIZ CARD & SIDEBAR GRID)
       ========================================================= */
    .main-layout {
      display: grid;
      grid-template-columns: 1fr 320px;
      gap: 16px;
      align-items: start;
    }

    /* =========================================================
       QUESTION CARD (SINGLE CARD VIEW)
       ========================================================= */
    .question-card {
      background: var(--bg-surface);
      backdrop-filter: blur(16px);
      -webkit-backdrop-filter: blur(16px);
      border: 1px solid var(--border-subtle);
      border-radius: var(--radius-lg);
      padding: 22px;
      box-shadow: var(--shadow-card);
      display: flex;
      flex-direction: column;
      gap: 18px;
      position: relative;
      transition: transform 0.2s ease, opacity 0.2s ease;
    }

    .card-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
      flex-wrap: wrap;
    }

    .q-meta {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }
    .q-number-badge {
      font-family: var(--font-display);
      font-size: 0.95rem;
      font-weight: 800;
      padding: 3px 10px;
      background: linear-gradient(135deg, var(--accent-primary), var(--accent-cyan));
      color: white;
      border-radius: var(--radius-md);
      box-shadow: 0 3px 10px var(--accent-primary-glow);
    }
    .q-module-tag {
      font-size: 0.75rem;
      font-weight: 600;
      color: var(--accent-cyan);
      background: rgba(6, 182, 212, 0.12);
      padding: 3px 8px;
      border-radius: var(--radius-full);
      border: 1px solid rgba(6, 182, 212, 0.25);
    }

    .card-actions {
      display: flex;
      align-items: center;
      gap: 6px;
    }
    .btn-bookmark {
      background: transparent;
      border: 1px solid var(--border-subtle);
      color: var(--text-secondary);
      width: 34px;
      height: 34px;
      border-radius: var(--radius-md);
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      transition: var(--transition-smooth);
    }
    .btn-bookmark.bookmarked {
      background: var(--color-bookmark-bg);
      color: var(--color-bookmark);
      border-color: var(--color-bookmark);
    }
    .btn-bookmark svg {
      width: 17px;
      height: 17px;
    }

    /* Question Title */
    .q-title {
      font-family: var(--font-display);
      font-size: 1.15rem;
      font-weight: 700;
      line-height: 1.5;
      color: var(--text-primary);
      letter-spacing: -0.01em;
    }

    /* Options List */
    .options-grid {
      display: flex;
      flex-direction: column;
      gap: 10px;
    }

    .option-btn {
      position: relative;
      display: flex;
      align-items: flex-start;
      gap: 12px;
      padding: 13px 15px;
      border-radius: var(--radius-md);
      border: 1.5px solid var(--border-subtle);
      background: var(--bg-surface-glass);
      color: var(--text-primary);
      text-align: left;
      font-family: var(--font-main);
      font-size: 0.95rem;
      cursor: pointer;
      transition: var(--transition-smooth);
      outline: none;
      user-select: none;
      min-height: 48px;
    }

    .option-btn:active:not(.disabled) {
      transform: scale(0.985);
    }

    .option-btn:hover:not(.disabled) {
      background: var(--bg-surface-glass-hover);
      border-color: var(--border-focus);
    }

    .opt-key {
      width: 28px;
      height: 28px;
      border-radius: 7px;
      background: rgba(255, 255, 255, 0.08);
      border: 1px solid var(--border-subtle);
      display: flex;
      align-items: center;
      justify-content: center;
      font-family: var(--font-display);
      font-weight: 700;
      font-size: 0.88rem;
      color: var(--text-secondary);
      flex-shrink: 0;
      transition: var(--transition-smooth);
      margin-top: 1px;
    }
    .opt-text {
      flex: 1;
      line-height: 1.45;
      font-weight: 500;
    }
    .opt-status-icon {
      width: 22px;
      height: 22px;
      flex-shrink: 0;
      display: none;
      align-items: center;
      justify-content: center;
      margin-top: 2px;
    }
    .opt-status-icon svg {
      width: 18px;
      height: 18px;
    }

    /* Selected state in Exam Mode */
    .option-btn.selected {
      background: rgba(99, 102, 241, 0.18);
      border-color: var(--accent-primary);
    }
    .option-btn.selected .opt-key {
      background: var(--accent-primary);
      color: white;
      border-color: var(--accent-primary);
    }

    /* Correct Feedback State (Practice / Review Mode) */
    .option-btn.is-correct {
      background: var(--color-correct-bg) !important;
      border-color: var(--color-correct-border) !important;
      box-shadow: 0 0 16px var(--color-correct-glow);
      animation: popSuccess 0.4s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }
    .option-btn.is-correct .opt-key {
      background: var(--color-correct);
      color: white;
      border-color: var(--color-correct);
    }
    .option-btn.is-correct .opt-status-icon {
      display: flex;
      color: var(--color-correct);
    }

    /* Wrong Feedback State */
    .option-btn.is-wrong {
      background: var(--color-wrong-bg) !important;
      border-color: var(--color-wrong-border) !important;
      box-shadow: 0 0 16px var(--color-wrong-glow);
      animation: shakeError 0.45s ease-in-out;
    }
    .option-btn.is-wrong .opt-key {
      background: var(--color-wrong);
      color: white;
      border-color: var(--color-wrong);
    }
    .option-btn.is-wrong .opt-status-icon {
      display: flex;
      color: var(--color-wrong);
    }

    /* Highlight correct answer when user picked wrong */
    .option-btn.should-be-correct {
      border: 2px dashed var(--color-correct) !important;
      background: rgba(16, 185, 129, 0.1) !important;
    }
    .option-btn.should-be-correct .opt-key {
      background: var(--color-correct);
      color: white;
    }

    @keyframes popSuccess {
      0% { transform: scale(0.96); }
      50% { transform: scale(1.02); }
      100% { transform: scale(1); }
    }

    @keyframes shakeError {
      0%, 100% { transform: translateX(0); }
      20%, 60% { transform: translateX(-6px); }
      40%, 80% { transform: translateX(6px); }
    }

    /* Instant Feedback Box */
    .feedback-banner {
      display: none;
      padding: 12px 14px;
      border-radius: var(--radius-md);
      font-size: 0.88rem;
      font-weight: 600;
      flex-direction: column;
      gap: 6px;
      animation: slideInUp 0.25s ease;
    }
    .feedback-banner.correct {
      display: flex;
      background: var(--color-correct-bg);
      border: 1px solid var(--color-correct-border);
      color: var(--color-correct);
    }
    .feedback-banner.wrong {
      display: flex;
      background: var(--color-wrong-bg);
      border: 1px solid var(--color-wrong-border);
      color: var(--color-wrong);
    }
    .feedback-banner svg {
      width: 20px;
      height: 20px;
      flex-shrink: 0;
    }
    @keyframes slideInUp {
      from { opacity: 0; transform: translateY(8px); }
      to { opacity: 1; transform: translateY(0); }
    }

    /* Card Footer Navigation */
    .card-footer {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding-top: 12px;
      border-top: 1px solid var(--border-subtle);
      gap: 8px;
    }

    .btn-nav {
      padding: 10px 18px;
      border-radius: var(--radius-md);
      border: 1px solid var(--border-subtle);
      background: var(--bg-surface-elevated);
      color: var(--text-primary);
      font-family: var(--font-main);
      font-size: 0.88rem;
      font-weight: 600;
      cursor: pointer;
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      transition: var(--transition-smooth);
      flex: 1;
      min-height: 44px;
    }
    .btn-nav:hover:not(:disabled), .btn-nav:active:not(:disabled) {
      background: var(--bg-surface-glass-hover);
      border-color: var(--border-focus);
    }
    .btn-nav:disabled {
      opacity: 0.4;
      cursor: not-allowed;
    }
    .btn-nav.primary {
      background: var(--accent-primary);
      color: white;
      border-color: var(--accent-primary);
      box-shadow: 0 4px 12px var(--accent-primary-glow);
    }
    .btn-nav svg {
      width: 16px;
      height: 16px;
    }

    /* Mobile Quick Open Grid Button */
    .btn-open-grid-mobile {
      display: none;
    }

    /* =========================================================
       QUESTION GRID SIDEBAR & MOBILE DRAWER
       ========================================================= */
    .sidebar-card {
      background: var(--bg-surface);
      backdrop-filter: blur(16px);
      -webkit-backdrop-filter: blur(16px);
      border: 1px solid var(--border-subtle);
      border-radius: var(--radius-lg);
      padding: 18px;
      box-shadow: var(--shadow-card);
      display: flex;
      flex-direction: column;
      gap: 14px;
      position: sticky;
      top: 86px;
      max-height: calc(100vh - 110px);
      overflow-y: auto;
    }

    .sidebar-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      border-bottom: 1px solid var(--border-subtle);
      padding-bottom: 10px;
      gap: 8px;
    }
    .sidebar-title {
      font-family: var(--font-display);
      font-size: 1rem;
      font-weight: 700;
      color: var(--text-primary);
      display: flex;
      align-items: center;
      gap: 6px;
      white-space: nowrap;
    }

    .grid-filter-select {
      background: var(--bg-surface-glass);
      border: 1px solid var(--border-subtle);
      border-radius: var(--radius-sm);
      color: var(--text-primary);
      padding: 4px 8px;
      font-size: 0.78rem;
      font-family: var(--font-main);
      outline: none;
      cursor: pointer;
    }

    /* Question Matrix Grid */
    .q-matrix-grid {
      display: grid;
      grid-template-columns: repeat(auto-fill, minmax(34px, 1fr));
      gap: 5px;
    }

    .q-grid-btn {
      width: 100%;
      aspect-ratio: 1;
      border-radius: var(--radius-sm);
      border: 1px solid var(--border-subtle);
      background: var(--bg-surface-glass);
      color: var(--text-secondary);
      font-family: var(--font-display);
      font-size: 0.78rem;
      font-weight: 700;
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      transition: var(--transition-smooth);
      position: relative;
      min-height: 34px;
    }
    .q-grid-btn:hover, .q-grid-btn:active {
      background: var(--bg-surface-glass-hover);
      color: var(--text-primary);
      border-color: var(--border-focus);
    }

    .q-grid-btn.current {
      border: 2px solid var(--accent-cyan);
      box-shadow: 0 0 10px var(--accent-cyan-glow);
      color: white;
    }

    .q-grid-btn.correct {
      background: var(--color-correct);
      border-color: var(--color-correct);
      color: white;
    }
    .q-grid-btn.wrong {
      background: var(--color-wrong);
      border-color: var(--color-wrong);
      color: white;
    }
    .q-grid-btn.answered-exam {
      background: var(--accent-primary);
      border-color: var(--accent-primary);
      color: white;
    }
    .q-grid-btn.bookmarked::after {
      content: '';
      position: absolute;
      top: 2px;
      right: 2px;
      width: 6px;
      height: 6px;
      border-radius: 50%;
      background: var(--color-bookmark);
    }

    .legend-row {
      display: flex;
      flex-wrap: wrap;
      gap: 8px 12px;
      padding-top: 8px;
      border-top: 1px solid var(--border-subtle);
      font-size: 0.72rem;
      color: var(--text-secondary);
    }
    .legend-item {
      display: flex;
      align-items: center;
      gap: 4px;
    }
    .legend-dot {
      width: 8px;
      height: 8px;
      border-radius: 2px;
    }

    /* Submit Button */
    .btn-submit-exam {
      width: 100%;
      padding: 11px;
      border-radius: var(--radius-md);
      border: none;
      background: linear-gradient(135deg, var(--accent-primary), var(--accent-cyan));
      color: white;
      font-family: var(--font-display);
      font-size: 0.95rem;
      font-weight: 700;
      cursor: pointer;
      box-shadow: 0 4px 12px var(--accent-primary-glow);
      display: flex;
      align-items: center;
      justify-content: center;
      gap: 8px;
      transition: var(--transition-smooth);
      min-height: 44px;
    }

    /* =========================================================
       ALL QUESTIONS LIST VIEW (CONTINUOUS SCROLL MODE)
       ========================================================= */
    .list-view-container {
      display: none;
      flex-direction: column;
      gap: 16px;
    }
    .list-view-container.active {
      display: flex;
    }

    /* =========================================================
       MODALS & DIALOGS
       ========================================================= */
    .modal-backdrop {
      position: fixed;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      background: rgba(0, 0, 0, 0.8);
      backdrop-filter: blur(10px);
      z-index: 1000;
      display: none;
      align-items: center;
      justify-content: center;
      padding: 16px;
      animation: fadeIn 0.2s ease;
    }
    .modal-backdrop.open {
      display: flex;
    }
    @keyframes fadeIn {
      from { opacity: 0; }
      to { opacity: 1; }
    }

    .modal-box {
      background: var(--bg-surface-elevated);
      border: 1px solid var(--border-subtle);
      border-radius: var(--radius-lg);
      max-width: 580px;
      width: 100%;
      padding: 24px;
      box-shadow: 0 20px 50px rgba(0, 0, 0, 0.5);
      position: relative;
      max-height: 88vh;
      overflow-y: auto;
      animation: scaleUp 0.25s cubic-bezier(0.175, 0.885, 0.32, 1.275);
    }
    @keyframes scaleUp {
      from { transform: scale(0.92); opacity: 0; }
      to { transform: scale(1); opacity: 1; }
    }

    .modal-close-btn {
      position: absolute;
      top: 16px;
      right: 16px;
      width: 32px;
      height: 32px;
      border-radius: 50%;
      border: 1px solid var(--border-subtle);
      background: var(--bg-surface-glass);
      color: var(--text-secondary);
      cursor: pointer;
      display: flex;
      align-items: center;
      justify-content: center;
      transition: var(--transition-smooth);
    }
    .modal-close-btn:hover {
      color: var(--text-primary);
      background: var(--bg-surface-glass-hover);
    }

    /* Score Circle in Result Modal */
    .result-score-section {
      text-align: center;
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 10px;
      margin-bottom: 20px;
    }
    .score-circle-wrapper {
      position: relative;
      width: 130px;
      height: 130px;
    }
    .score-circle-svg {
      width: 100%;
      height: 100%;
      transform: rotate(-90deg);
    }
    .score-circle-bg {
      fill: none;
      stroke: rgba(255, 255, 255, 0.1);
      stroke-width: 10;
    }
    .score-circle-progress {
      fill: none;
      stroke: var(--accent-primary);
      stroke-width: 10;
      stroke-linecap: round;
      stroke-dasharray: 377;
      stroke-dashoffset: 377;
      transition: stroke-dashoffset 1.5s ease-out, stroke 0.5s ease;
    }
    .score-text-inner {
      position: absolute;
      top: 50%;
      left: 50%;
      transform: translate(-50%, -50%);
      font-family: var(--font-display);
      font-size: 1.6rem;
      font-weight: 800;
      color: var(--text-primary);
    }
    .score-rating {
      font-family: var(--font-display);
      font-size: 1.3rem;
      font-weight: 700;
    }

    .module-breakdown-list {
      display: flex;
      flex-direction: column;
      gap: 8px;
      margin: 16px 0;
    }
    .mod-stat-item {
      display: flex;
      flex-direction: column;
      gap: 3px;
      font-size: 0.8rem;
    }
    .mod-stat-header {
      display: flex;
      justify-content: space-between;
      font-weight: 600;
    }
    .mod-stat-bar {
      height: 6px;
      background: rgba(255, 255, 255, 0.08);
      border-radius: 3px;
      overflow: hidden;
    }
    .mod-stat-fill {
      height: 100%;
      background: var(--accent-primary);
      border-radius: 3px;
      width: 0%;
      transition: width 1s ease;
    }

    .modal-actions {
      display: flex;
      gap: 10px;
      margin-top: 20px;
      flex-wrap: wrap;
    }

    /* Confetti Canvas */
    #confetti-canvas {
      position: fixed;
      top: 0;
      left: 0;
      width: 100%;
      height: 100%;
      pointer-events: none;
      z-index: 9999;
    }

    /* Keyboard Shortcuts Table */
    .shortcut-table {
      width: 100%;
      border-collapse: collapse;
      margin-top: 12px;
      font-size: 0.85rem;
    }
    .shortcut-table td {
      padding: 8px 6px;
      border-bottom: 1px solid var(--border-subtle);
    }
    .kbd {
      padding: 2px 6px;
      background: var(--bg-surface-glass);
      border: 1px solid var(--border-subtle);
      border-radius: 5px;
      font-family: var(--font-mono);
      font-size: 0.75rem;
      font-weight: 700;
      color: var(--accent-cyan);
    }

    /* =========================================================
       RESPONSIVE DESIGN FOR SMARTPHONES & TABLETS
       ========================================================= */
    @media (max-width: 768px) {
      .app-container {
        padding: 8px 10px 90px;
        gap: 12px;
      }

      .header {
        padding: 10px 14px;
        border-radius: var(--radius-md);
        top: 6px;
      }
      .brand-logo {
        width: 32px;
        height: 32px;
      }
      .brand-text h1 {
        font-size: 0.95rem;
      }
      .brand-text p {
        display: none;
      }
      .icon-btn {
        width: 32px;
        height: 32px;
      }
      #btn-shortcuts {
        display: none; /* Shortcuts modal button hidden on phones */
      }

      .control-panel {
        padding: 12px 14px;
        border-radius: var(--radius-md);
        gap: 10px;
      }
      .control-top-row {
        flex-direction: column;
        align-items: stretch;
      }
      .mode-tabs {
        width: 100%;
      }
      .mode-tab {
        flex: 1;
        justify-content: center;
        padding: 8px 10px;
        font-size: 0.78rem;
      }
      .quick-tools {
        justify-content: space-between;
        width: 100%;
      }
      .tool-btn {
        flex: 1;
        justify-content: center;
        font-size: 0.75rem;
        padding: 7px 8px;
      }

      .main-layout {
        grid-template-columns: 1fr;
        gap: 12px;
      }

      .question-card {
        padding: 16px;
        border-radius: var(--radius-md);
        gap: 14px;
      }
      .q-title {
        font-size: 1.05rem;
      }
      .option-btn {
        padding: 11px 12px;
        font-size: 0.9rem;
        gap: 10px;
      }
      .opt-key {
        width: 26px;
        height: 26px;
        font-size: 0.8rem;
      }

      /* On Mobile: Question Grid is a slide-up Bottom Drawer */
      .sidebar-card {
        position: fixed;
        bottom: 0;
        left: 0;
        right: 0;
        top: auto;
        max-height: 75vh;
        z-index: 500;
        border-radius: 20px 20px 0 0;
        background: var(--bg-surface-elevated);
        box-shadow: 0 -10px 40px rgba(0, 0, 0, 0.6);
        border: 1px solid var(--border-subtle);
        transform: translateY(105%);
        transition: transform 0.3s cubic-bezier(0.4, 0, 0.2, 1);
        padding: 16px;
      }
      .sidebar-card.open-drawer {
        transform: translateY(0);
      }
      .drawer-backdrop {
        position: fixed;
        top: 0;
        left: 0;
        width: 100%;
        height: 100%;
        background: rgba(0, 0, 0, 0.6);
        backdrop-filter: blur(4px);
        z-index: 499;
        display: none;
      }
      .drawer-backdrop.active {
        display: block;
      }
      .drawer-handle {
        width: 36px;
        height: 4px;
        background: rgba(255, 255, 255, 0.2);
        border-radius: 2px;
        margin: -6px auto 10px;
        cursor: pointer;
      }

      /* Sticky Mobile Bottom Floating Action Bar */
      .mobile-bottom-bar {
        position: fixed;
        bottom: 0;
        left: 0;
        right: 0;
        background: var(--bg-surface-elevated);
        backdrop-filter: blur(20px);
        -webkit-backdrop-filter: blur(20px);
        border-top: 1px solid var(--border-subtle);
        padding: 8px 12px max(8px, env(safe-area-inset-bottom));
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 8px;
        z-index: 300;
        box-shadow: 0 -4px 20px rgba(0, 0, 0, 0.3);
      }
      .mobile-bottom-bar .btn-nav {
        padding: 8px 12px;
        font-size: 0.82rem;
        min-height: 40px;
      }

      .card-footer {
        display: none; /* Use sticky mobile bottom bar instead */
      }
    }

    @media (min-width: 769px) {
      .mobile-bottom-bar {
        display: none !important;
      }
      .drawer-backdrop {
        display: none !important;
      }
      .drawer-handle {
        display: none !important;
      }
    }

    /* Print Styles */
    @media print {
      body { background: white; color: black; }
      .header, .control-panel, .sidebar-card, .btn-nav, .ambient-glow, .icon-btn, .mobile-bottom-bar { display: none !important; }
      .app-container { max-width: 100%; padding: 0; }
      .question-card { border: 1px solid #ddd; break-inside: avoid; margin-bottom: 20px; box-shadow: none; }
      .option-btn { border: 1px solid #ccc; background: none !important; color: black !important; }
      .list-view-container { display: flex !important; }
      #single-view-container { display: none !important; }
    }
  </style>
</head>
<body>
  <!-- Ambient background lighting -->
  <div class="ambient-glow glow-1"></div>
  <div class="ambient-glow glow-2"></div>

  <!-- Confetti Canvas -->
  <canvas id="confetti-canvas"></canvas>

  <!-- Mobile Drawer Backdrop -->
  <div class="drawer-backdrop" id="drawer-backdrop" onclick="toggleMobileDrawer()"></div>

  <div class="app-container">
    <!-- =========================================================
         TOP HEADER BAR
         ========================================================= -->
    <header class="header">
      <div class="brand-section">
        <div class="brand-logo" title="Ôn thi trắc nghiệm ĐHKS">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path stroke-linecap="round" stroke-linejoin="round" d="M12 6.253v13m0-13C10.832 5.477 9.246 5 7.5 5S4.168 5.477 3 6.253v13C4.168 18.477 5.754 18 7.5 18s3.332.477 4.5 1.253m0-13C13.168 5.477 14.754 5 16.5 5c1.747 0 3.332.477 4.5 1.253v13C19.832 18.477 18.247 18 16.5 18c-1.746 0-3.332.477-4.5 1.253" />
          </svg>
        </div>
        <div class="brand-text">
          <h1>ÔN TẬP TIN HỌC ĐHKS</h1>
          <p>Tài liệu trắc nghiệm chuẩn 6 Module &bull; 79 Câu hỏi</p>
        </div>
      </div>

      <div class="header-actions">
        <!-- Streak counter -->
        <div class="streak-badge" id="streak-badge" title="Chuỗi trả lời đúng liên tiếp">
          <span>🔥</span>
          <span id="streak-count">0</span>
        </div>

        <!-- Exam Countdown Timer -->
        <div class="timer-display" id="exam-timer" title="Thời gian làm bài còn lại">
          <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <circle cx="12" cy="12" r="10"></circle>
            <polyline points="12 6 12 12 16 14"></polyline>
          </svg>
          <span id="timer-text">45:00</span>
        </div>

        <!-- Sound Toggle -->
        <button class="icon-btn" id="btn-toggle-sound" title="Bật/Tắt âm thanh (M)">
          <svg id="icon-sound-on" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"></polygon>
            <path d="M19.07 4.93a10 10 0 0 1 0 14.14M15.54 8.46a5 5 0 0 1 0 7.07"></path>
          </svg>
          <svg id="icon-sound-off" style="display:none;" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"></polygon>
            <line x1="23" y1="9" x2="17" y2="15"></line>
            <line x1="17" y1="9" x2="23" y2="15"></line>
          </svg>
        </button>

        <!-- Keyboard Shortcuts Help (Desktop) -->
        <button class="icon-btn" id="btn-shortcuts" title="Xem danh sách phím tắt (?)">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <circle cx="12" cy="12" r="10"></circle>
            <path d="M9.09 9a3 3 0 0 1 5.83 1c0 2-3 3-3 3"></path>
            <line x1="12" y1="17" x2="12.01" y2="17"></line>
          </svg>
        </button>

        <!-- Theme Toggle -->
        <button class="icon-btn" id="btn-toggle-theme" title="Đổi giao diện Sáng / Tối">
          <svg id="icon-moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path>
          </svg>
          <svg id="icon-sun" style="display:none;" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <circle cx="12" cy="12" r="5"></circle>
            <line x1="12" y1="1" x2="12" y2="3"></line>
            <line x1="12" y1="21" x2="12" y2="23"></line>
            <line x1="4.22" y1="4.22" x2="5.64" y2="5.64"></line>
            <line x1="18.36" y1="18.36" x2="19.78" y2="19.78"></line>
            <line x1="1" y1="12" x2="3" y2="12"></line>
            <line x1="21" y1="12" x2="23" y2="12"></line>
            <line x1="4.22" y1="19.78" x2="5.64" y2="18.36"></line>
            <line x1="18.36" y1="5.64" x2="19.78" y2="4.22"></line>
          </svg>
        </button>
      </div>
    </header>

    <!-- =========================================================
         CONTROL PANEL & FILTERS
         ========================================================= -->
    <section class="control-panel">
      <div class="control-top-row">
        <!-- Mode selection -->
        <div class="mode-tabs">
          <button class="mode-tab active" id="tab-practice" onclick="setMode('practice')">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.77-3.77a6 6 0 0 1-7.94 7.94l-6.91 6.91a2.12 2.12 0 0 1-3-3l6.91-6.91a6 6 0 0 1 7.94-7.94l-3.76 3.76z"></path>
            </svg>
            Luyện tập
          </button>
          <button class="mode-tab" id="tab-exam" onclick="setMode('exam')">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <circle cx="12" cy="12" r="10"></circle>
              <polyline points="12 6 12 12 14 14"></polyline>
            </svg>
            Thi thử (Bấm giờ)
          </button>
        </div>

        <!-- Quick Tools -->
        <div class="quick-tools">
          <button class="tool-btn" id="btn-toggle-view" onclick="toggleViewMode()" title="Chuyển chế độ xem">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <line x1="8" y1="6" x2="21" y2="6"></line>
              <line x1="8" y1="12" x2="21" y2="12"></line>
              <line x1="8" y1="18" x2="21" y2="18"></line>
              <line x1="3" y1="6" x2="3.01" y2="6"></line>
              <line x1="3" y1="12" x2="3.01" y2="12"></line>
              <line x1="3" y1="18" x2="3.01" y2="18"></line>
            </svg>
            <span id="view-mode-text">Dạng cuộn</span>
          </button>

          <button class="tool-btn" id="btn-shuffle" onclick="shuffleCurrentQuestions()" title="Trộn câu hỏi và đáp án">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <polyline points="16 3 21 3 21 8"></polyline>
              <line x1="4" y1="20" x2="21" y2="3"></line>
              <polyline points="21 16 21 21 16 21"></polyline>
              <line x1="15" y1="15" x2="21" y2="21"></line>
              <line x1="4" y1="4" x2="9" y2="9"></line>
            </svg>
            Đảo đề
          </button>

          <button class="tool-btn" id="btn-reset" onclick="resetQuiz()" title="Làm lại từ đầu">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"></path>
              <path d="M3 3v5h5"></path>
            </svg>
            Làm lại
          </button>
        </div>
      </div>

      <!-- Module Chips Filter Carousel -->
      <div class="module-scroll-wrapper" id="module-filters">
        <button class="module-chip active" onclick="filterByModule('ALL')">
          Tất cả <span class="badge" id="badge-all">79</span>
        </button>
        <button class="module-chip" onclick="filterByModule('MODULE 01')">
          M1: Hiểu biết CNTT <span class="badge">20</span>
        </button>
        <button class="module-chip" onclick="filterByModule('MODULE 02')">
          M2: Máy tính <span class="badge">10</span>
        </button>
        <button class="module-chip" onclick="filterByModule('MODULE 03')">
          M3: Word <span class="badge">14</span>
        </button>
        <button class="module-chip" onclick="filterByModule('MODULE 04')">
          M4: Excel <span class="badge">12</span>
        </button>
        <button class="module-chip" onclick="filterByModule('MODULE 05')">
          M5: PowerPoint <span class="badge">13</span>
        </button>
        <button class="module-chip" onclick="filterByModule('MODULE 06')">
          M6: Internet <span class="badge">10</span>
        </button>
        <button class="module-chip" onclick="filterByModule('BOOKMARKED')">
          ⭐ Đã lưu <span class="badge" id="badge-bookmarked">0</span>
        </button>
      </div>

      <!-- Live Statistics & Progress Track -->
      <div class="stats-progress-bar">
        <div class="progress-track">
          <div class="progress-fill" id="progress-fill"></div>
        </div>
        <div class="stats-pills">
          <div class="stat-pill total">
            <span>Tiến độ:</span>
            <strong id="stat-progress-text">0 / 79</strong>
          </div>
          <div class="stat-pill correct">
            <span>✓ Đúng:</span>
            <strong id="stat-correct-count">0</strong>
          </div>
          <div class="stat-pill wrong">
            <span>✗ Sai:</span>
            <strong id="stat-wrong-count">0</strong>
          </div>
          <div class="stat-pill" style="color: var(--accent-primary);">
            <span>Tỉ lệ:</span>
            <strong id="stat-accuracy-text">0%</strong>
          </div>
        </div>
      </div>
    </section>

    <!-- =========================================================
         MAIN WORKSPACE: CARD VIEW VS SIDEBAR
         ========================================================= -->
    <main class="main-layout">
      <!-- Left side: Question display container -->
      <section class="content-area">
        <!-- SINGLE QUESTION CARD VIEW -->
        <div id="single-view-container">
          <article class="question-card" id="current-question-card">
            <header class="card-header">
              <div class="q-meta">
                <span class="q-number-badge" id="q-badge">Câu 1 / 79</span>
                <span class="q-module-tag" id="q-module-tag">MODULE 01: HIỂU BIẾT VỀ CNTT</span>
              </div>
              <div class="card-actions">
                <button class="btn-bookmark" id="btn-card-bookmark" onclick="toggleBookmarkCurrent()" title="Đánh dấu câu hỏi này (F)">
                  <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon>
                  </svg>
                </button>
              </div>
            </header>

            <h2 class="q-title" id="q-title">Đang tải câu hỏi...</h2>

            <!-- Options Grid (A, B, C, D) -->
            <div class="options-grid" id="options-container">
              <!-- Dynamically populated via JS -->
            </div>

            <!-- Instant Feedback Banner (Practice Mode) -->
            <div class="feedback-banner" id="feedback-banner">
              <div style="display:flex; align-items:center; gap:8px;">
                <span id="feedback-icon"></span>
                <span id="feedback-message">Chính xác! Đáp án đúng là A</span>
              </div>
            </div>

            <!-- Desktop Navigation Controls -->
            <footer class="card-footer">
              <button class="btn-nav" id="btn-prev" onclick="goToPrevQuestion()">
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <polyline points="15 18 9 12 15 6"></polyline>
                </svg>
                Câu trước (←)
              </button>

              <button class="btn-nav primary" id="btn-next" onclick="goToNextQuestion()">
                Câu tiếp (→)
                <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <polyline points="9 18 15 12 9 6"></polyline>
                </svg>
              </button>
            </footer>
          </article>
        </div>

        <!-- CONTINUOUS LIST VIEW -->
        <div class="list-view-container" id="list-view-container">
          <!-- Dynamically populated when toggling list mode -->
        </div>
      </section>

      <!-- Right side: Question Matrix Grid Sidebar (Drawer on Mobile) -->
      <aside class="sidebar-card" id="sidebar-matrix">
        <div class="drawer-handle" onclick="toggleMobileDrawer()"></div>
        <div class="sidebar-header">
          <div class="sidebar-title">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <rect x="3" y="3" width="7" height="7"></rect>
              <rect x="14" y="3" width="7" height="7"></rect>
              <rect x="14" y="14" width="7" height="7"></rect>
              <rect x="3" y="14" width="7" height="7"></rect>
            </svg>
            Bản đồ câu hỏi
          </div>
          <div style="display:flex; align-items:center; gap:6px;">
            <select class="grid-filter-select" id="grid-filter-select" onchange="filterGridDisplay(this.value)">
              <option value="ALL">Tất cả</option>
              <option value="UNANSWERED">Chưa làm</option>
              <option value="ANSWERED">Đã làm</option>
              <option value="WRONG">Câu sai</option>
              <option value="BOOKMARKED">Đã lưu</option>
            </select>
            <button class="icon-btn" onclick="toggleMobileDrawer()" style="width:28px; height:28px;" title="Đóng drawer">✕</button>
          </div>
        </div>

        <!-- 79-question matrix grid -->
        <div class="q-matrix-grid" id="question-matrix-grid">
          <!-- Filled dynamically by JavaScript -->
        </div>

        <!-- Matrix Legends -->
        <div class="legend-row">
          <div class="legend-item">
            <span class="legend-dot" style="background: var(--color-correct);"></span>
            <span>Đúng</span>
          </div>
          <div class="legend-item">
            <span class="legend-dot" style="background: var(--color-wrong);"></span>
            <span>Sai</span>
          </div>
          <div class="legend-item">
            <span class="legend-dot" style="background: var(--accent-primary);"></span>
            <span>Đã chọn</span>
          </div>
          <div class="legend-item">
            <span class="legend-dot" style="background: var(--bg-surface-glass); border:1px solid var(--border-subtle);"></span>
            <span>Chưa làm</span>
          </div>
          <div class="legend-item">
            <span class="legend-dot" style="background: var(--color-bookmark);"></span>
            <span>Đã lưu</span>
          </div>
        </div>

        <!-- Submit Exam Button -->
        <button class="btn-submit-exam" id="btn-submit-exam" onclick="confirmSubmitExam()">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <polyline points="20 6 9 17 4 12"></polyline>
          </svg>
          Nộp bài & Chấm điểm
        </button>
      </aside>
    </main>
  </div>

  <!-- =========================================================
       STICKY BOTTOM NAVIGATION BAR (FOR SMARTPHONES)
       ========================================================= -->
  <nav class="mobile-bottom-bar" id="mobile-bottom-bar">
    <button class="btn-nav" id="btn-mobile-prev" onclick="goToPrevQuestion()">
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
        <polyline points="15 18 9 12 15 6"></polyline>
      </svg>
      Trước
    </button>

    <button class="btn-nav" id="btn-mobile-drawer-toggle" onclick="toggleMobileDrawer()" style="flex:1.2; background:var(--bg-surface-glass); border-color:var(--border-focus);">
      <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2">
        <rect x="3" y="3" width="7" height="7"></rect>
        <rect x="14" y="3" width="7" height="7"></rect>
        <rect x="14" y="14" width="7" height="7"></rect>
        <rect x="3" y="14" width="7" height="7"></rect>
      </svg>
      <span id="mobile-grid-btn-text">Bản đồ (1/79)</span>
    </button>

    <button class="btn-nav primary" id="btn-mobile-next" onclick="goToNextQuestion()">
      Tiếp
      <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
        <polyline points="9 18 15 12 9 6"></polyline>
      </svg>
    </button>
  </nav>

  <!-- =========================================================
       RESULT & SUMMARY MODAL
       ========================================================= -->
  <div class="modal-backdrop" id="modal-result">
    <div class="modal-box">
      <button class="modal-close-btn" onclick="closeModal('modal-result')" title="Đóng">✕</button>
      
      <div class="result-score-section">
        <h2 style="font-family: var(--font-display); font-size: 1.35rem; font-weight: 800;">KẾT QUẢ BÀI THI</h2>
        
        <div class="score-circle-wrapper">
          <svg class="score-circle-svg" viewBox="0 0 140 140">
            <circle class="score-circle-bg" cx="70" cy="70" r="60"></circle>
            <circle class="score-circle-progress" id="modal-score-progress" cx="70" cy="70" r="60"></circle>
          </svg>
          <div class="score-text-inner" id="modal-score-number">0 / 79</div>
        </div>

        <div class="score-rating" id="modal-score-rating">Xuất sắc!</div>
        <p style="color: var(--text-secondary); font-size: 0.85rem;" id="modal-score-detail">Thời gian hoàn thành: 18 phút 30 giây</p>
      </div>

      <!-- Performance by Module -->
      <h3 style="font-family: var(--font-display); font-size: 0.95rem; margin-bottom: 10px; color: var(--text-primary);">
        Chi tiết kết quả theo 6 Module:
      </h3>
      <div class="module-breakdown-list" id="modal-module-stats">
        <!-- Injected via JS -->
      </div>

      <div class="modal-actions">
        <button class="btn-nav primary" style="flex:1; justify-content:center; min-height:44px;" onclick="reviewWrongQuestionsOnly()">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M1 4v6h6"></path>
            <path d="M3.51 15a9 9 0 1 0 2.13-9.36L1 10"></path>
          </svg>
          Luyện lại các câu sai
        </button>
        <button class="btn-nav" style="flex:1; justify-content:center; min-height:44px;" onclick="closeModal('modal-result')">
          Xem lại toàn bộ bài
        </button>
      </div>
    </div>
  </div>

  <!-- =========================================================
       KEYBOARD SHORTCUTS MODAL
       ========================================================= -->
  <div class="modal-backdrop" id="modal-shortcuts">
    <div class="modal-box">
      <button class="modal-close-btn" onclick="closeModal('modal-shortcuts')">✕</button>
      <h2 style="font-family: var(--font-display); font-size: 1.2rem; font-weight: 700; margin-bottom: 10px;">
        ⌨️ Bảng Phím Tắt Tiện Ích
      </h2>
      <p style="color: var(--text-secondary); font-size: 0.8rem; margin-bottom: 14px;">
        Sử dụng phím tắt giúp bạn làm bài trắc nghiệm nhanh hơn!
      </p>

      <table class="shortcut-table">
        <tbody>
          <tr>
            <td><span class="kbd">A</span> <span class="kbd">B</span> <span class="kbd">C</span> <span class="kbd">D</span> hoặc <span class="kbd">1</span> <span class="kbd">2</span> <span class="kbd">3</span> <span class="kbd">4</span></td>
            <td>Chọn đáp án A, B, C, D</td>
          </tr>
          <tr>
            <td><span class="kbd">←</span> hoặc <span class="kbd">J</span></td>
            <td>Quay lại câu trước</td>
          </tr>
          <tr>
            <td><span class="kbd">→</span> hoặc <span class="kbd">K</span> / <span class="kbd">Enter</span></td>
            <td>Chuyển câu tiếp</td>
          </tr>
          <tr>
            <td><span class="kbd">F</span></td>
            <td>Đánh dấu câu (Bookmark)</td>
          </tr>
          <tr>
            <td><span class="kbd">M</span></td>
            <td>Bật / Tắt âm thanh</td>
          </tr>
          <tr>
            <td><span class="kbd">Esc</span></td>
            <td>Đóng cửa sổ thông báo</td>
          </tr>
        </tbody>
      </table>

      <div style="margin-top: 18px; text-align: right;">
        <button class="btn-nav primary" style="flex:none; padding:8px 20px;" onclick="closeModal('modal-shortcuts')">Đã hiểu</button>
      </div>
    </div>
  </div>

  <!-- =========================================================
       JAVASCRIPT LOGIC & EMBEDDED QUESTIONS DATA
       ========================================================= -->
  <script>
    /* Full 79 questions parsed from Tai_lieu_on_tap_DHKS.docx */
    const RAW_QUESTIONS = ''' + quiz_json_str + ''';

    /* =========================================================
       AUDIO SYNTHESIZER (Web Audio API - No External Files)
       ========================================================= */
    class SoundEffects {
      constructor() {
        this.ctx = null;
        this.enabled = true;
      }

      init() {
        if (!this.ctx) {
          const AudioContext = window.AudioContext || window.webkitAudioContext;
          if (AudioContext) {
            this.ctx = new AudioContext();
          }
        }
        if (this.ctx && this.ctx.state === 'suspended') {
          this.ctx.resume();
        }
      }

      playCorrect() {
        if (!this.enabled) return;
        this.init();
        if (!this.ctx) return;

        const now = this.ctx.currentTime;
        const notes = [659.25, 783.99, 1046.50];
        notes.forEach((freq, index) => {
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          osc.type = 'sine';
          osc.frequency.setValueAtTime(freq, now + index * 0.08);

          gain.gain.setValueAtTime(0.001, now + index * 0.08);
          gain.gain.exponentialRampToValueAtTime(0.18, now + index * 0.08 + 0.03);
          gain.gain.exponentialRampToValueAtTime(0.001, now + index * 0.08 + 0.35);

          osc.connect(gain);
          gain.connect(this.ctx.destination);

          osc.start(now + index * 0.08);
          osc.stop(now + index * 0.08 + 0.4);
        });
      }

      playWrong() {
        if (!this.enabled) return;
        this.init();
        if (!this.ctx) return;

        const now = this.ctx.currentTime;
        const osc = this.ctx.createOscillator();
        const gain = this.ctx.createGain();
        osc.type = 'sawtooth';
        osc.frequency.setValueAtTime(180, now);
        osc.frequency.exponentialRampToValueAtTime(110, now + 0.25);

        gain.gain.setValueAtTime(0.15, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.3);

        const filter = this.ctx.createBiquadFilter();
        filter.type = 'lowpass';
        filter.frequency.setValueAtTime(400, now);

        osc.connect(filter);
        filter.connect(gain);
        gain.connect(this.ctx.destination);

        osc.start(now);
        osc.stop(now + 0.32);
      }

      playClick() {
        if (!this.enabled) return;
        this.init();
        if (!this.ctx) return;

        const now = this.ctx.currentTime;
        const osc = this.ctx.createOscillator();
        const gain = this.ctx.createGain();
        osc.type = 'sine';
        osc.frequency.setValueAtTime(800, now);
        osc.frequency.exponentialRampToValueAtTime(400, now + 0.04);

        gain.gain.setValueAtTime(0.08, now);
        gain.gain.exponentialRampToValueAtTime(0.001, now + 0.05);

        osc.connect(gain);
        gain.connect(this.ctx.destination);

        osc.start(now);
        osc.stop(now + 0.06);
      }

      playVictory() {
        if (!this.enabled) return;
        this.init();
        if (!this.ctx) return;

        const now = this.ctx.currentTime;
        const fanfare = [523.25, 659.25, 783.99, 1046.50, 1318.51];
        fanfare.forEach((freq, index) => {
          const osc = this.ctx.createOscillator();
          const gain = this.ctx.createGain();
          osc.type = 'triangle';
          osc.frequency.setValueAtTime(freq, now + index * 0.1);

          gain.gain.setValueAtTime(0.001, now + index * 0.1);
          gain.gain.exponentialRampToValueAtTime(0.2, now + index * 0.1 + 0.05);
          gain.gain.exponentialRampToValueAtTime(0.001, now + index * 0.1 + 0.6);

          osc.connect(gain);
          gain.connect(this.ctx.destination);

          osc.start(now + index * 0.1);
          osc.stop(now + index * 0.1 + 0.65);
        });
      }
    }

    const sound = new SoundEffects();

    /* =========================================================
       PURE JS CONFETTI CANNON
       ========================================================= */
    function triggerConfetti() {
      const canvas = document.getElementById('confetti-canvas');
      const ctx = canvas.getContext('2d');
      canvas.width = window.innerWidth;
      canvas.height = window.innerHeight;

      const particles = [];
      const colors = ['#6366f1', '#06b6d4', '#10b981', '#f59e0b', '#ec4899', '#8b5cf6'];

      for (let i = 0; i < 90; i++) {
        particles.push({
          x: canvas.width / 2,
          y: canvas.height / 2,
          radius: Math.random() * 5 + 3,
          color: colors[Math.floor(Math.random() * colors.length)],
          vx: (Math.random() - 0.5) * 16,
          vy: (Math.random() - 0.7) * 15 - 4,
          gravity: 0.35,
          alpha: 1,
          decay: Math.random() * 0.015 + 0.01,
          rotation: Math.random() * 360,
          vRot: (Math.random() - 0.5) * 10
        });
      }

      function update() {
        ctx.clearRect(0, 0, canvas.width, canvas.height);
        let alive = 0;

        particles.forEach(p => {
          p.x += p.vx;
          p.y += p.vy;
          p.vy += p.gravity;
          p.alpha -= p.decay;
          p.rotation += p.vRot;

          if (p.alpha > 0) {
            alive++;
            ctx.save();
            ctx.translate(p.x, p.y);
            ctx.rotate((p.rotation * Math.PI) / 180);
            ctx.globalAlpha = p.alpha;
            ctx.fillStyle = p.color;
            ctx.fillRect(-p.radius, -p.radius, p.radius * 2, p.radius * 1.5);
            ctx.restore();
          }
        });

        if (alive > 0) {
          requestAnimationFrame(update);
        } else {
          ctx.clearRect(0, 0, canvas.width, canvas.height);
        }
      }

      update();
    }

    /* =========================================================
       APP STATE MANAGEMENT
       ========================================================= */
    const state = {
      allQuestions: [...RAW_QUESTIONS],
      activeQuestions: [...RAW_QUESTIONS],
      currentIndex: 0,
      mode: 'practice',
      viewMode: 'single',
      currentModule: 'ALL',
      userAnswers: {},
      bookmarked: new Set(JSON.parse(localStorage.getItem('quiz_bookmarks') || '[]')),
      streak: 0,
      examTimeRemaining: 45 * 60,
      examTimerInterval: null,
      examSubmitted: false,
      isMobileDrawerOpen: false
    };

    /* =========================================================
       INITIALIZATION
       ========================================================= */
    document.addEventListener('DOMContentLoaded', () => {
      loadPreferences();
      renderActiveQuestions();
      updateStats();
      setupKeyboardShortcuts();
      setupTouchSwipeGestures();

      window.addEventListener('resize', () => {
        const canvas = document.getElementById('confetti-canvas');
        if (canvas) {
          canvas.width = window.innerWidth;
          canvas.height = window.innerHeight;
        }
      });
    });

    function loadPreferences() {
      const savedSound = localStorage.getItem('quiz_sound');
      if (savedSound !== null) {
        sound.enabled = savedSound === 'true';
        updateSoundButtonIcon();
      }

      const savedTheme = localStorage.getItem('quiz_theme') || 'dark';
      document.documentElement.setAttribute('data-theme', savedTheme);
      updateThemeButtonIcon(savedTheme);

      updateBookmarkBadge();
    }

    /* =========================================================
       TOUCH SWIPE GESTURES FOR MOBILE (← SWIPE →)
       ========================================================= */
    function setupTouchSwipeGestures() {
      let touchStartX = 0;
      let touchStartY = 0;
      let touchEndX = 0;
      let touchEndY = 0;

      const card = document.getElementById('current-question-card');
      if (!card) return;

      card.addEventListener('touchstart', e => {
        touchStartX = e.changedTouches[0].screenX;
        touchStartY = e.changedTouches[0].screenY;
      }, { passive: true });

      card.addEventListener('touchend', e => {
        touchEndX = e.changedTouches[0].screenX;
        touchEndY = e.changedTouches[0].screenY;
        handleSwipeGesture();
      }, { passive: true });

      function handleSwipeGesture() {
        const diffX = touchEndX - touchStartX;
        const diffY = touchEndY - touchStartY;

        // Ensure horizontal swipe is dominant and exceeds threshold (50px)
        if (Math.abs(diffX) > Math.abs(diffY) && Math.abs(diffX) > 50) {
          if (diffX < 0) {
            // Swiped left -> Next question
            goToNextQuestion();
          } else {
            // Swiped right -> Prev question
            goToPrevQuestion();
          }
        }
      }
    }

    /* =========================================================
       MOBILE DRAWER CONTROLS
       ========================================================= */
    function toggleMobileDrawer() {
      const sidebar = document.getElementById('sidebar-matrix');
      const backdrop = document.getElementById('drawer-backdrop');
      state.isMobileDrawerOpen = !state.isMobileDrawerOpen;

      if (state.isMobileDrawerOpen) {
        sidebar.classList.add('open-drawer');
        backdrop.classList.add('active');
        document.body.style.overflow = 'hidden';
      } else {
        sidebar.classList.remove('open-drawer');
        backdrop.classList.remove('active');
        document.body.style.overflow = '';
      }
    }

    function closeMobileDrawer() {
      if (state.isMobileDrawerOpen) {
        toggleMobileDrawer();
      }
    }

    /* =========================================================
       RENDER & DISPLAY LOGIC
       ========================================================= */
    function renderActiveQuestions() {
      if (state.activeQuestions.length === 0) {
        document.getElementById('q-title').textContent = 'Không tìm thấy câu hỏi nào phù hợp với bộ lọc hiện tại.';
        document.getElementById('options-container').innerHTML = '';
        document.getElementById('feedback-banner').style.display = 'none';
        return;
      }

      if (state.currentIndex >= state.activeQuestions.length) {
        state.currentIndex = 0;
      }

      renderSingleCard();
      renderMatrixGrid();
      if (state.viewMode === 'list') {
        renderListView();
      }

      // Update mobile bottom bar indicators
      const mobileBtnText = document.getElementById('mobile-grid-btn-text');
      if (mobileBtnText) {
        mobileBtnText.textContent = `Bản đồ (${state.currentIndex + 1}/${state.activeQuestions.length})`;
      }
    }

    function renderSingleCard() {
      const q = state.activeQuestions[state.currentIndex];
      if (!q) return;

      document.getElementById('q-badge').textContent = `Câu ${state.currentIndex + 1} / ${state.activeQuestions.length}`;
      document.getElementById('q-module-tag').textContent = q.module;
      document.getElementById('q-title').textContent = q.question;

      const isBookmarked = state.bookmarked.has(q.id);
      const btnBookmark = document.getElementById('btn-card-bookmark');
      btnBookmark.classList.toggle('bookmarked', isBookmarked);

      const optionsContainer = document.getElementById('options-container');
      optionsContainer.innerHTML = '';

      const userAnswer = state.userAnswers[q.id];
      const isAnswered = userAnswer !== undefined;

      ['A', 'B', 'C', 'D'].forEach(optKey => {
        if (!q.options[optKey]) return;

        const optBtn = document.createElement('button');
        optBtn.className = 'option-btn';
        optBtn.setAttribute('data-option', optKey);

        let statusIconHTML = '';
        if (state.mode === 'practice' && isAnswered) {
          if (optKey === q.answer) {
            optBtn.classList.add('is-correct');
            statusIconHTML = `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><polyline points="20 6 9 17 4 12"></polyline></svg>`;
          } else if (optKey === userAnswer) {
            optBtn.classList.add('is-wrong');
            statusIconHTML = `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="3"><line x1="18" y1="6" x2="6" y2="18"></line><line x1="6" y1="6" x2="18" y2="18"></line></svg>`;
          } else {
            optBtn.classList.add('disabled');
          }
        } else if (state.mode === 'exam') {
          if (state.examSubmitted) {
            if (optKey === q.answer) {
              optBtn.classList.add('is-correct');
            } else if (optKey === userAnswer) {
              optBtn.classList.add('is-wrong');
            }
            optBtn.classList.add('disabled');
          } else if (optKey === userAnswer) {
            optBtn.classList.add('selected');
          }
        }

        optBtn.innerHTML = `
          <div class="opt-key">${optKey}</div>
          <div class="opt-text">${escapeHtml(q.options[optKey])}</div>
          <div class="opt-status-icon">${statusIconHTML}</div>
        `;

        optBtn.onclick = () => handleSelectOption(q.id, optKey);
        optionsContainer.appendChild(optBtn);
      });

      const feedbackBanner = document.getElementById('feedback-banner');
      if (state.mode === 'practice' && isAnswered) {
        const isCorrect = userAnswer === q.answer;
        feedbackBanner.className = `feedback-banner ${isCorrect ? 'correct' : 'wrong'}`;
        document.getElementById('feedback-icon').innerHTML = isCorrect 
          ? `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path><polyline points="22 4 12 14.01 9 11.01"></polyline></svg>`
          : `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"></circle><line x1="15" y1="9" x2="9" y2="15"></line><line x1="9" y1="9" x2="15" y2="15"></line></svg>`;
        
        document.getElementById('feedback-message').innerHTML = isCorrect 
          ? `Chính xác! Đáp án đúng là <strong>${q.answer}</strong>`
          : `Bạn chọn <strong>${userAnswer}</strong>. Đáp án đúng: <strong>${q.answer}: ${escapeHtml(q.options[q.answer])}</strong>`;
      } else {
        feedbackBanner.style.display = 'none';
      }

      // Update Desktop and Mobile Nav Buttons
      const isFirst = state.currentIndex === 0;
      const isLast = state.currentIndex === state.activeQuestions.length - 1;
      
      document.getElementById('btn-prev').disabled = isFirst;
      document.getElementById('btn-next').disabled = isLast;

      const mPrev = document.getElementById('btn-mobile-prev');
      const mNext = document.getElementById('btn-mobile-next');
      if (mPrev) mPrev.disabled = isFirst;
      if (mNext) mNext.disabled = isLast;
    }

    function renderMatrixGrid() {
      const grid = document.getElementById('question-matrix-grid');
      grid.innerHTML = '';

      state.activeQuestions.forEach((q, idx) => {
        const btn = document.createElement('button');
        btn.className = 'q-grid-btn';
        btn.textContent = idx + 1;
        btn.title = `Câu ${idx + 1}: ${q.question.substring(0, 40)}...`;

        if (idx === state.currentIndex && state.viewMode === 'single') {
          btn.classList.add('current');
        }

        const ans = state.userAnswers[q.id];
        if (state.mode === 'practice' && ans !== undefined) {
          btn.classList.add(ans === q.answer ? 'correct' : 'wrong');
        } else if (state.mode === 'exam') {
          if (state.examSubmitted) {
            btn.classList.add(ans === q.answer ? 'correct' : (ans ? 'wrong' : ''));
          } else if (ans !== undefined) {
            btn.classList.add('answered-exam');
          }
        }

        if (state.bookmarked.has(q.id)) {
          btn.classList.add('bookmarked');
        }

        btn.onclick = () => {
          sound.playClick();
          closeMobileDrawer();
          goToQuestion(idx);
        };
        grid.appendChild(btn);
      });
    }

    function renderListView() {
      const listContainer = document.getElementById('list-view-container');
      listContainer.innerHTML = '';

      state.activeQuestions.forEach((q, idx) => {
        const card = document.createElement('article');
        card.className = 'question-card';
        card.id = `q-card-list-${idx}`;

        const userAnswer = state.userAnswers[q.id];
        const isAnswered = userAnswer !== undefined;

        let optionsHTML = '';
        ['A', 'B', 'C', 'D'].forEach(optKey => {
          if (!q.options[optKey]) return;
          let extraClass = '';
          if (state.mode === 'practice' && isAnswered) {
            if (optKey === q.answer) extraClass = 'is-correct';
            else if (optKey === userAnswer) extraClass = 'is-wrong';
          } else if (state.mode === 'exam') {
            if (state.examSubmitted) {
              if (optKey === q.answer) extraClass = 'is-correct';
              else if (optKey === userAnswer) extraClass = 'is-wrong';
            } else if (optKey === userAnswer) {
              extraClass = 'selected';
            }
          }

          optionsHTML += `
            <button class="option-btn ${extraClass}" onclick="handleSelectOption(${q.id}, '${optKey}')">
              <div class="opt-key">${optKey}</div>
              <div class="opt-text">${escapeHtml(q.options[optKey])}</div>
            </button>
          `;
        });

        card.innerHTML = `
          <header class="card-header">
            <div class="q-meta">
              <span class="q-number-badge">Câu ${idx + 1}</span>
              <span class="q-module-tag">${q.module}</span>
            </div>
            <button class="btn-bookmark ${state.bookmarked.has(q.id) ? 'bookmarked' : ''}" onclick="toggleBookmarkId(${q.id})">
              <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"></polygon></svg>
            </button>
          </header>
          <h3 class="q-title" style="font-size:1.05rem;">${q.question}</h3>
          <div class="options-grid">${optionsHTML}</div>
        `;
        listContainer.appendChild(card);
      });
    }

    /* =========================================================
       USER ACTIONS & INTERACTION LOGIC
       ========================================================= */
    function handleSelectOption(questionId, selectedKey) {
      const q = state.allQuestions.find(item => item.id === questionId);
      if (!q) return;

      if (state.mode === 'practice' && state.userAnswers[questionId] !== undefined) {
        return;
      }
      if (state.mode === 'exam' && state.examSubmitted) {
        return;
      }

      state.userAnswers[questionId] = selectedKey;

      if (state.mode === 'practice') {
        const isCorrect = selectedKey === q.answer;
        if (isCorrect) {
          state.streak++;
          sound.playCorrect();
          if (state.streak >= 3) {
            triggerConfetti();
          }
        } else {
          state.streak = 0;
          sound.playWrong();
        }
        updateStreakUI();
      } else {
        sound.playClick();
      }

      updateStats();
      renderActiveQuestions();
    }

    function goToPrevQuestion() {
      if (state.currentIndex > 0) {
        sound.playClick();
        state.currentIndex--;
        renderActiveQuestions();
        window.scrollTo({ top: 0, behavior: 'smooth' });
      }
    }

    function goToNextQuestion() {
      if (state.currentIndex < state.activeQuestions.length - 1) {
        sound.playClick();
        state.currentIndex++;
        renderActiveQuestions();
        window.scrollTo({ top: 0, behavior: 'smooth' });
      }
    }

    function goToQuestion(index) {
      if (index >= 0 && index < state.activeQuestions.length) {
        state.currentIndex = index;
        if (state.viewMode === 'list') {
          const el = document.getElementById(`q-card-list-${index}`);
          if (el) el.scrollIntoView({ behavior: 'smooth', block: 'center' });
        } else {
          window.scrollTo({ top: 0, behavior: 'smooth' });
        }
        renderActiveQuestions();
      }
    }

    function toggleBookmarkCurrent() {
      const q = state.activeQuestions[state.currentIndex];
      if (!q) return;
      toggleBookmarkId(q.id);
    }

    function toggleBookmarkId(id) {
      sound.playClick();
      if (state.bookmarked.has(id)) {
        state.bookmarked.delete(id);
      } else {
        state.bookmarked.add(id);
      }
      localStorage.setItem('quiz_bookmarks', JSON.stringify([...state.bookmarked]));
      updateBookmarkBadge();
      renderActiveQuestions();
    }

    function updateBookmarkBadge() {
      const badge = document.getElementById('badge-bookmarked');
      if (badge) badge.textContent = state.bookmarked.size;
    }

    function updateStreakUI() {
      const badge = document.getElementById('streak-badge');
      const count = document.getElementById('streak-count');
      count.textContent = state.streak;
      if (state.streak >= 3) {
        badge.classList.add('fire');
      } else {
        badge.classList.remove('fire');
      }
    }

    /* =========================================================
       FILTER & MODE SWITCHING
       ========================================================= */
    function setMode(newMode) {
      if (state.mode === newMode) return;
      sound.playClick();
      state.mode = newMode;

      document.getElementById('tab-practice').classList.toggle('active', newMode === 'practice');
      document.getElementById('tab-exam').classList.toggle('active', newMode === 'exam');

      const timerEl = document.getElementById('exam-timer');
      const submitBtn = document.getElementById('btn-submit-exam');

      if (newMode === 'exam') {
        timerEl.classList.add('active');
        submitBtn.style.display = 'flex';
        startExamTimer();
      } else {
        timerEl.classList.remove('active');
        submitBtn.style.display = 'none';
        stopExamTimer();
      }

      state.currentIndex = 0;
      renderActiveQuestions();
      updateStats();
    }

    function toggleViewMode() {
      sound.playClick();
      state.viewMode = state.viewMode === 'single' ? 'list' : 'single';
      
      const singleContainer = document.getElementById('single-view-container');
      const listContainer = document.getElementById('list-view-container');
      const text = document.getElementById('view-mode-text');

      if (state.viewMode === 'list') {
        singleContainer.style.display = 'none';
        listContainer.classList.add('active');
        text.textContent = 'Từng câu';
        renderListView();
      } else {
        singleContainer.style.display = 'block';
        listContainer.classList.remove('active');
        text.textContent = 'Dạng cuộn';
        renderSingleCard();
      }
    }

    function filterByModule(moduleKey) {
      sound.playClick();
      state.currentModule = moduleKey;

      const chips = document.querySelectorAll('.module-chip');
      chips.forEach(chip => chip.classList.remove('active'));
      event?.currentTarget?.classList.add('active');

      if (moduleKey === 'ALL') {
        state.activeQuestions = [...state.allQuestions];
      } else if (moduleKey === 'BOOKMARKED') {
        state.activeQuestions = state.allQuestions.filter(q => state.bookmarked.has(q.id));
      } else {
        state.activeQuestions = state.allQuestions.filter(q => q.module.toUpperCase().includes(moduleKey.toUpperCase()));
      }

      state.currentIndex = 0;
      renderActiveQuestions();
      updateStats();
    }

    function filterGridDisplay(type) {
      sound.playClick();
      if (type === 'ALL') {
        state.activeQuestions = [...state.allQuestions];
      } else if (type === 'UNANSWERED') {
        state.activeQuestions = state.allQuestions.filter(q => state.userAnswers[q.id] === undefined);
      } else if (type === 'ANSWERED') {
        state.activeQuestions = state.allQuestions.filter(q => state.userAnswers[q.id] !== undefined);
      } else if (type === 'WRONG') {
        state.activeQuestions = state.allQuestions.filter(q => state.userAnswers[q.id] !== undefined && state.userAnswers[q.id] !== q.answer);
      } else if (type === 'BOOKMARKED') {
        state.activeQuestions = state.allQuestions.filter(q => state.bookmarked.has(q.id));
      }
      state.currentIndex = 0;
      renderActiveQuestions();
    }

    function shuffleCurrentQuestions() {
      sound.playClick();
      for (let i = state.activeQuestions.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [state.activeQuestions[i], state.activeQuestions[j]] = [state.activeQuestions[j], state.activeQuestions[i]];
      }
      state.currentIndex = 0;
      renderActiveQuestions();
    }

    function resetQuiz() {
      if (confirm('Bạn có chắc muốn đặt lại bài thi và làm lại từ đầu?')) {
        sound.playClick();
        state.userAnswers = {};
        state.streak = 0;
        state.currentIndex = 0;
        state.examSubmitted = false;
        state.examTimeRemaining = 45 * 60;
        updateStreakUI();
        updateStats();
        renderActiveQuestions();
      }
    }

    /* =========================================================
       EXAM TIMER & SUBMISSION
       ========================================================= */
    function startExamTimer() {
      stopExamTimer();
      state.examTimerInterval = setInterval(() => {
        if (state.examTimeRemaining > 0) {
          state.examTimeRemaining--;
          updateTimerDisplay();
        } else {
          stopExamTimer();
          alert('Hết giờ làm bài! Hệ thống sẽ tự động nộp bài.');
          submitExam();
        }
      }, 1000);
      updateTimerDisplay();
    }

    function stopExamTimer() {
      if (state.examTimerInterval) {
        clearInterval(state.examTimerInterval);
        state.examTimerInterval = null;
      }
    }

    function updateTimerDisplay() {
      const minutes = Math.floor(state.examTimeRemaining / 60);
      const seconds = state.examTimeRemaining % 60;
      const formatted = `${String(minutes).padStart(2, '0')}:${String(seconds).padStart(2, '0')}`;
      
      const timerText = document.getElementById('timer-text');
      const timerEl = document.getElementById('exam-timer');
      timerText.textContent = formatted;

      if (state.examTimeRemaining <= 5 * 60) {
        timerEl.classList.add('warning');
      } else {
        timerEl.classList.remove('warning');
      }
    }

    function confirmSubmitExam() {
      const total = state.activeQuestions.length;
      const answered = state.activeQuestions.filter(q => state.userAnswers[q.id] !== undefined).length;
      const unanswered = total - answered;

      let msg = `Bạn đã làm ${answered}/${total} câu.`;
      if (unanswered > 0) {
        msg += ` Còn ${unanswered} câu chưa làm. Bạn có muốn nộp bài?`;
      } else {
        msg += ' Bạn có chắc chắn muốn nộp bài để chấm điểm?';
      }

      if (confirm(msg)) {
        closeMobileDrawer();
        submitExam();
      }
    }

    function submitExam() {
      stopExamTimer();
      state.examSubmitted = true;

      let correctCount = 0;
      const moduleStats = {};

      state.activeQuestions.forEach(q => {
        const mod = q.module;
        if (!moduleStats[mod]) {
          moduleStats[mod] = { total: 0, correct: 0 };
        }
        moduleStats[mod].total++;

        if (state.userAnswers[q.id] === q.answer) {
          correctCount++;
          moduleStats[mod].correct++;
        }
      });

      const total = state.activeQuestions.length;
      const percentage = Math.round((correctCount / total) * 100);

      if (percentage >= 70) {
        sound.playVictory();
        triggerConfetti();
      }

      document.getElementById('modal-score-number').textContent = `${correctCount}/${total}`;
      
      let rating = 'Cần cố gắng thêm!';
      let color = 'var(--color-wrong)';
      if (percentage >= 90) {
        rating = '🌟 Xuất sắc!';
        color = 'var(--color-correct)';
      } else if (percentage >= 80) {
        rating = '🎉 Giỏi!';
        color = 'var(--color-correct)';
      } else if (percentage >= 65) {
        rating = '👍 Đạt yêu cầu!';
        color = 'var(--accent-cyan)';
      }

      const ratingEl = document.getElementById('modal-score-rating');
      ratingEl.textContent = `${rating} (${percentage}%)`;
      ratingEl.style.color = color;

      const circle = document.getElementById('modal-score-progress');
      const circumference = 2 * Math.PI * 60;
      const offset = circumference - (percentage / 100) * circumference;
      circle.style.strokeDashoffset = offset;
      circle.style.stroke = color;

      const modContainer = document.getElementById('modal-module-stats');
      modContainer.innerHTML = '';

      Object.entries(moduleStats).forEach(([modName, stats]) => {
        const modPct = Math.round((stats.correct / stats.total) * 100);
        const item = document.createElement('div');
        item.className = 'mod-stat-item';
        item.innerHTML = `
          <div class="mod-stat-header">
            <span>${modName}</span>
            <span><strong>${stats.correct}/${stats.total}</strong> (${modPct}%)</span>
          </div>
          <div class="mod-stat-bar">
            <div class="mod-stat-fill" style="width: ${modPct}%;"></div>
          </div>
        `;
        modContainer.appendChild(item);
      });

      openModal('modal-result');
      renderActiveQuestions();
      updateStats();
    }

    function reviewWrongQuestionsOnly() {
      closeModal('modal-result');
      const wrongList = state.allQuestions.filter(q => state.userAnswers[q.id] !== undefined && state.userAnswers[q.id] !== q.answer);
      if (wrongList.length === 0) {
        alert('Chúc mừng! Bạn không làm sai câu nào.');
        return;
      }
      state.activeQuestions = wrongList;
      state.mode = 'practice';
      document.getElementById('tab-practice').classList.add('active');
      document.getElementById('tab-exam').classList.remove('active');
      state.currentIndex = 0;
      renderActiveQuestions();
      updateStats();
    }

    /* =========================================================
       STATS & METRICS CALCULATION
       ========================================================= */
    function updateStats() {
      const total = state.activeQuestions.length;
      let answered = 0;
      let correct = 0;
      let wrong = 0;

      state.activeQuestions.forEach(q => {
        const userAns = state.userAnswers[q.id];
        if (userAns !== undefined) {
          answered++;
          if (userAns === q.answer) correct++;
          else wrong++;
        }
      });

      document.getElementById('stat-progress-text').textContent = `${answered} / ${total}`;
      document.getElementById('stat-correct-count').textContent = correct;
      document.getElementById('stat-wrong-count').textContent = wrong;

      const accuracy = answered > 0 ? Math.round((correct / answered) * 100) : 0;
      document.getElementById('stat-accuracy-text').textContent = `${accuracy}%`;

      const progressPct = total > 0 ? (answered / total) * 100 : 0;
      document.getElementById('progress-fill').style.width = `${progressPct}%`;
    }

    /* =========================================================
       KEYBOARD SHORTCUTS & CONTROLS
       ========================================================= */
    function setupKeyboardShortcuts() {
      window.addEventListener('keydown', e => {
        if (['INPUT', 'TEXTAREA', 'SELECT'].includes(e.target.tagName)) return;

        const key = e.key.toUpperCase();

        if (['A', 'B', 'C', 'D'].includes(key)) {
          const q = state.activeQuestions[state.currentIndex];
          if (q) handleSelectOption(q.id, key);
        } else if (['1', '2', '3', '4'].includes(key)) {
          const mapping = { '1': 'A', '2': 'B', '3': 'C', '4': 'D' };
          const q = state.activeQuestions[state.currentIndex];
          if (q) handleSelectOption(q.id, mapping[key]);
        } else if (key === 'ARROWLEFT' || key === 'J') {
          goToPrevQuestion();
        } else if (key === 'ARROWRIGHT' || key === 'K') {
          goToNextQuestion();
        } else if (key === 'F') {
          toggleBookmarkCurrent();
        } else if (key === 'M') {
          toggleSound();
        } else if (key === '?' || key === '/') {
          e.preventDefault();
          openModal('modal-shortcuts');
        } else if (key === 'ESCAPE') {
          closeAllModals();
          closeMobileDrawer();
        }
      });

      document.getElementById('btn-toggle-sound').onclick = toggleSound;
      document.getElementById('btn-toggle-theme').onclick = toggleTheme;
      document.getElementById('btn-shortcuts').onclick = () => openModal('modal-shortcuts');
    }

    function toggleSound() {
      sound.enabled = !sound.enabled;
      localStorage.setItem('quiz_sound', sound.enabled);
      updateSoundButtonIcon();
      if (sound.enabled) sound.playClick();
    }

    function updateSoundButtonIcon() {
      document.getElementById('icon-sound-on').style.display = sound.enabled ? 'block' : 'none';
      document.getElementById('icon-sound-off').style.display = sound.enabled ? 'none' : 'block';
    }

    function toggleTheme() {
      sound.playClick();
      const current = document.documentElement.getAttribute('data-theme') || 'dark';
      const next = current === 'dark' ? 'light' : 'dark';
      document.documentElement.setAttribute('data-theme', next);
      localStorage.setItem('quiz_theme', next);
      updateThemeButtonIcon(next);
    }

    function updateThemeButtonIcon(theme) {
      document.getElementById('icon-moon').style.display = theme === 'dark' ? 'block' : 'none';
      document.getElementById('icon-sun').style.display = theme === 'dark' ? 'none' : 'block';
    }

    /* =========================================================
       MODAL CONTROLLERS
       ========================================================= */
    function openModal(modalId) {
      sound.playClick();
      document.getElementById(modalId).classList.add('open');
    }

    function closeModal(modalId) {
      sound.playClick();
      document.getElementById(modalId).classList.remove('open');
    }

    function closeAllModals() {
      document.querySelectorAll('.modal-backdrop').forEach(m => m.classList.remove('open'));
    }

    function escapeHtml(str) {
      if (!str) return '';
      return str
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;")
        .replace(/'/g, "&#039;");
    }
  </script>
</body>
</html>
'''

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_template)

print(f"Successfully generated updated mobile-responsive index.html ({len(html_template)} bytes)")
