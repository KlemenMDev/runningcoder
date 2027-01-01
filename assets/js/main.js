const toggle = document.querySelector(".menu-toggle");
const nav = document.querySelector("#main-nav");

if (toggle && nav) {
    function menu(open) {
        nav.classList.toggle("open", open);
        toggle.setAttribute("aria-expanded", String(open));
        toggle.textContent = open ? "✕" : "☰";
    }
    toggle.addEventListener("click", () => menu(!nav.classList.contains("open")));
    nav.addEventListener("click", () => menu(false));
    document.addEventListener("keydown", event => {
        if (event.key === "Escape" && nav.classList.contains("open")) {
            menu(false);
            toggle.focus();
        }
    });
    matchMedia("(max-width: 768px)").addEventListener("change", () => menu(false));
}

async function latestArticles(grid) {
    try {
        const response = await fetch("data/articles.json");
        if (!response.ok) throw new Error();
        const articles = await response.json();
        if (!articles.length) throw new Error();
        const cards = articles.sort((a, b) => b.date.localeCompare(a.date)).slice(0, 3).map(item => {
            const link = document.createElement("a");
            link.className = "card card-body feature";
            link.href = "blog/article.html?id=" + encodeURIComponent(item.id);
            for (const [tag, value, style] of [
                ["span", item.category.toUpperCase(), "eyebrow"],
                ["h3", item.title, ""],
                ["p", item.excerpt, ""],
                ["small", item.readTime + "  →", "project-link"]
            ]) {
                const child = document.createElement(tag);
                child.textContent = value;
                child.className = style;
                link.append(child);
            }
            return link;
        });
        grid.replaceChildren(...cards);
    } catch {
        grid.textContent = "Visit Insights for training notes and development updates.";
    }
}

const articleGrid = document.getElementById("home-articles");
if (articleGrid) latestArticles(articleGrid);
