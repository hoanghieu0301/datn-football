function formatVietnamDateTime(dateString) {
    if (!dateString) return '---';
    let s = String(dateString).trim();
    if (s.includes('T') && !s.endsWith('Z') && s.length === 19) {
        s += 'Z';
    }
    const d = new Date(s);
    if (isNaN(d.getTime())) return dateString;
    const formatter = new Intl.DateTimeFormat('vi-VN', {
        timeZone: 'Asia/Ho_Chi_Minh',
        hour: '2-digit',
        minute: '2-digit',
        day: '2-digit',
        month: '2-digit',
        year: 'numeric',
        hour12: false
    });
    const parts = formatter.formatToParts(d);
    let hour = '', minute = '', day = '', month = '', year = '';
    parts.forEach(p => {
        if (p.type === 'hour') hour = p.value;
        if (p.type === 'minute') minute = p.value;
        if (p.type === 'day') day = p.value;
        if (p.type === 'month') month = p.value;
        if (p.type === 'year') year = p.value;
    });
    return `${hour}:${minute} - ${day}/${month}/${year}`;
}

console.log("HD5JI60QVD formatted:", formatVietnamDateTime('2026-11-18T18:40:06'));
console.log("HDQEQG2X4B formatted:", formatVietnamDateTime('2026-11-15T22:09:53'));
