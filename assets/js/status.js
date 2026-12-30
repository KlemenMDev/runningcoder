(() => {
    'use strict';
    const root = document.getElementById('live');
    if (!root) return;
    const byId = id => document.getElementById(id);
    const set = (id, value) => { byId(id).textContent = value ?? ''; };
    const timezone = 'Europe/Ljubljana';
    const dateKey = (date = new Date()) => {
        const parts = new Intl.DateTimeFormat('en-GB', { timeZone: timezone, year: 'numeric', month: '2-digit', day: '2-digit' }).formatToParts(date);
        const part = type => parts.find(p => p.type === type).value;
        return [part('year'), part('month'), part('day')].join('-');
    };
    const dateMs = key => /^\d{4}-\d{2}-\d{2}$/.test(key || '') ? Date.parse(key + 'T00:00:00Z') : NaN;
    const niceDate = key => Number.isFinite(dateMs(key)) ? new Intl.DateTimeFormat('en-GB', { timeZone: 'UTC', day: 'numeric', month: 'short', year: 'numeric' }).format(dateMs(key)) : 'Unknown date';
    const dayDiff = (date, today) => Math.round((dateMs(date) - dateMs(today)) / 86400000);
    function monday(today) {
        const d = new Date(dateMs(today));
        d.setUTCDate(d.getUTCDate() - (d.getUTCDay() + 6) % 7);
        return d.toISOString().slice(0, 10);
    }
    const node = (tag, cls, value) => {
        const el = document.createElement(tag);
        if (cls) el.className = cls;
        if (value != null) el.textContent = value;
        return el;
    };
    function render(data) {
        const today = dateKey();
        const dateEl = byId('live-today-date');
        dateEl.dateTime = today;
        dateEl.textContent = niceDate(today);
        set('live-updated', Number.isFinite(dateMs(data.updated)) ? 'Last published: ' + niceDate(data.updated) : 'Last publication date unavailable');
        const sessions = (Array.isArray(data.training) ? data.training : []).filter(s => s.date === today);
        const list = byId('live-sessions');
        list.replaceChildren();
        if (!sessions.length) list.append(node('p', '', 'No training published for today yet.'));
        sessions.forEach(s => {
            const block = node('div', 'live-session');
            const head = node('div', 'live-session-top');
            const state = ['planned', 'completed', 'rest', 'cancelled'].includes(s.status) ? s.status : 'update';
            head.append(node('strong', '', s.title || 'Training'), node('span', 'live-session-state', state));
            block.append(head);
            if (s.sport) block.append(node('p', '', s.sport));
            if (s.description) block.append(node('p', '', s.description));
            const metrics = Array.isArray(s.metrics) ? s.metrics.filter(m => m.label && m.value != null) : [];
            if (metrics.length) {
                const grid = node('dl', 'live-metrics');
                metrics.forEach(m => {
                    const cell = node('div');
                    cell.append(node('dt', '', m.label), node('dd', '', m.value));
                    grid.append(cell);
                });
                block.append(grid);
            }
            list.append(block);
        });
        const w = data.weekly || {};
        const current = w.weekStart === monday(today);
        const target = Number.isFinite(w.targetKm) && w.targetKm > 0;
        const actual = Number.isFinite(w.completedKm) && w.completedKm >= 0;
        const bar = byId('live-progress');
        bar.hidden = !(current && target && actual);
        if (!bar.hidden) { bar.max = w.targetKm; bar.value = Math.min(w.completedKm, w.targetKm); }
        set('live-weekly', current && actual ? w.completedKm + (target ? ' / ' + w.targetKm : '') + ' km' : current && target ? w.targetKm + ' km target' : '—');
        set('live-weekly-detail', !current ? 'Weekly update pending.' : actual ? 'Running distance this week.' : 'Actual distance not published yet.');
        set('live-last-week', Number.isFinite(data.lastReportedWeekKm) ? 'Last reported week: ' + data.lastReportedWeekKm + ' km' : '');
        const races = (Array.isArray(data.races) ? data.races : []).filter(r => dayDiff(r.date, today) >= 0).sort((a, b) => a.date.localeCompare(b.date));
        const race = races[0];
        set('live-countdown', race ? (dayDiff(race.date, today) === 0 ? 'Race day' : dayDiff(race.date, today) + ' days') : '—');
        set('live-race', race?.name || 'No upcoming race published');
        set('live-race-detail', race ? niceDate(race.date) + (race.goal ? ' · Goal: ' + race.goal : '') : '');
        set('live-project', data.development?.project || '—');
        set('live-build', [data.development?.latest, data.development?.stack].filter(Boolean).join(' · '));
        set('live-learning', data.learning?.topic || '—');
        set('live-learning-detail', data.learning?.detail || '');
        const goals = byId('live-goals');
        goals.replaceChildren(...(Array.isArray(data.goals) ? data.goals : []).map(g => node('li', '', g)));
    }
    async function refresh() {
        try {
            const response = await fetch('data/status.json', { cache: 'no-store' });
            if (!response.ok) throw new Error('Status unavailable');
            render(await response.json());
        } catch (error) {
            set('live-updated', 'Status currently unavailable');
            set('live-sessions', 'Training status could not be loaded.');
            set('live-weekly-detail', 'Please check back later.');
            byId('live-progress').hidden = true;
        }
    }
    refresh();
    // Refresh on return to the tab and periodically if it stays open.
    document.addEventListener('visibilitychange', () => { if (!document.hidden) refresh(); });
    setInterval(refresh, 300000);
})();
