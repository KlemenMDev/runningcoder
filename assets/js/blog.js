
const articlesPath = "../data/articles.json";


async function loadArticles() {

    const response = await fetch(articlesPath);

    if (!response.ok) {
        throw new Error("Unable to load articles.");
    }

    return await response.json();
}


function createElement(tag, className, content) {

    const element = document.createElement(tag);

    if (className) {
        element.className = className;
    }

    if (content !== undefined && content !== null) {
        element.textContent = content;
    }

    return element;
}


function formatDate(date) {

    return new Date(`${date
        }T12: 00: 00`).toLocaleDateString(
            "en-GB",
            {
                day: "numeric",
                month: "short",
                year: "numeric"
            }
        );
}


function createArticleCard(article) {

    const card = createElement(
        "article",
        "article-card"
    );

    if (article.image) {

        const image = createElement(
            "img",
            "article-cover"
        );

        image.src = article.image;
        image.alt = article.imageAlt || article.title;
        image.loading = "lazy";

        card.appendChild(image);
    } else {

        card.appendChild(
            createElement(
                "div",
                "article-cover-placeholder",
                article.category
            )
        );
    }

    const content = createElement(
        "div",
        "article-card-content"
    );

    content.appendChild(
        createElement(
            "span",
            "article-category",
            article.category
        )
    );

    content.appendChild(
        createElement("h3",
            null, article.title)
    );

    content.appendChild(
        createElement("p",
            null, article.excerpt)
    );

    content.appendChild(
        createElement(
            "span",
            "article-meta",
            `${formatDate(article.date)
            } · ${article.readTime
            }`
        )
    );

    const link = createElement(
        "a",
        "read-link",
        "Read Article →"
    );

    link.href =
        `article.html?id=${encodeURIComponent(article.id)
        }`;

    content.appendChild(link);
    card.appendChild(content);

    return card;
}


async function initializeBlog() {

    const grid = document.getElementById("articles-grid");

    if (!grid) {
        return;
    }

    const search = document.getElementById("article-search");
    const count = document.getElementById("article-count");
    const message = document.getElementById("blog-message");

    const filters = document.querySelectorAll(
        ".category-button"
    );

    let activeCategory = "all";

    try {

        const articles = await loadArticles();

        articles.sort(
            (a, b) => b.date.localeCompare(a.date)
        );

        function renderArticles() {

            const query = search.value.toLowerCase().trim();

            const filtered = articles.filter(article => {

                const categoryMatch =
                    activeCategory === "all" ||
                    article.category === activeCategory;

                const searchableText = [
                    article.title,
                    article.excerpt,
                    article.category
                ].join(" ").toLowerCase();

                return categoryMatch &&
                    searchableText.includes(query);
            });

            grid.replaceChildren();

            filtered.forEach(article => {

                grid.appendChild(
                    createArticleCard(article)
                );
            });

            count.textContent =
                `${filtered.length
                } articles`;

            message.textContent =
                filtered.length === 0
                    ? "No matching articles yet." : "";
        }

        filters.forEach(button => {

            button.addEventListener("click", () => {

                filters.forEach(item => {

                    item.classList.remove("active");
                    item.setAttribute("aria-pressed",
                        "false");
                });

                button.classList.add("active");
                button.setAttribute("aria-pressed",
                    "true");

                activeCategory = button.dataset.category;

                renderArticles();
            });

            button.setAttribute(
                "aria-pressed",
                String(button.dataset.category === "all")
            );
        });

        search.addEventListener(
            "input",
            renderArticles
        );

        renderArticles();
    } catch (error) {

        message.textContent =
            "Unable to load articles. Please try again.";

        console.error(error);
    }
}


async function initializeArticle() {

    const page = document.getElementById("article-page");

    if (!page) {
        return;
    }

    try {

        const params = new URLSearchParams(
            window.location.search
        );

        const articleId = params.get("id");

        const articles = await loadArticles();

        const article = articles.find(
            item => item.id === articleId
        );

        if (!article) {

            page.textContent = "Article not found.";

            return;
        }

        document.title =
            `${article.title
            } | Running Coder`;

        page.replaceChildren();

        page.appendChild(
            createElement(
                "span",
                "article-category",
                article.category
            )
        );

        page.appendChild(
            createElement("h1",
                null, article.title)
        );

        page.appendChild(
            createElement(
                "div",
                "article-meta",
                `Klemen Magajne · ${formatDate(article.date)
                } · ${article.readTime
                }`
            )
        );

        if (article.image) {

            const image = createElement(
                "img",
                "article-page-cover"
            );

            image.src = article.image;
            image.alt = article.imageAlt || article.title;

            page.appendChild(image);
        }

        const body = createElement(
            "div",
            "article-body"
        );

        article.content.forEach(block => {

            if (block.type === "heading") {

                body.appendChild(
                    createElement("h2",
                        null, block.text)
                );
            } else if (block.type === "paragraph") {

                body.appendChild(
                    createElement("p",
                        null, block.text)
                );
            } else if (block.type === "list") {

                const list = createElement("ul");

                block.items.forEach(item => {

                    list.appendChild(
                        createElement("li",
                            null, item)
                    );
                });

                body.appendChild(list);
            }
        });

        page.appendChild(body);

        const ending = createElement(
            "div",
            "article-ending"
        );

        ending.appendChild(
            createElement(
                "h3",
                null,
                "Running Coder Insights"
            )
        );

        ending.appendChild(
            createElement(
                "p",
                null,
                "Exploring endurance, technology and continuous improvement."
            )
        );

        const backLink = createElement(
            "a",
            "button button-secondary",
            "← Back to Insights"
        );

        backLink.href = "index.html";

        ending.appendChild(backLink);
        page.appendChild(ending);
    } catch (error) {

        page.textContent = "Unable to load this article.";

        console.error(error);
    }
}


document.addEventListener("DOMContentLoaded", () => {

    initializeBlog();
    initializeArticle();
});
