const form = document.getElementById("question-form");
const questionInput = document.getElementById("question");
const askButton = document.getElementById("ask-button");
const buttonText = document.getElementById("button-text");
const answerCard = document.getElementById("answer-card");
const answerText = document.getElementById("answer-text");
const answerVersion = document.getElementById("answer-version");
const chips = document.querySelectorAll(".question-chip");
const apiStatus = document.getElementById("api-status");
const apiStatusText = document.getElementById("api-status-text");

// Проверка доступности FastAPI. Она не проверяет работоспособность Ollama.
async function checkHealth() {
    try {
        const response = await fetch("/health", { cache: "no-store" });
        if (!response.ok) {
            throw new Error("Health check failed");
        }
        apiStatus.dataset.state = "ok";
        apiStatusText.textContent = "API доступно";
    } catch (error) {
        apiStatus.dataset.state = "error";
        apiStatusText.textContent = "API недоступно";
    }
}

// Популярный вопрос подставляется в поле, но запрос не отправляется автоматически.
chips.forEach((chip) => {
    chip.addEventListener("click", () => {
        questionInput.value = chip.dataset.question;
        questionInput.focus();
    });
});

function setLoading(loading) {
    askButton.disabled = loading;
    questionInput.readOnly = loading;
    chips.forEach((chip) => {
        chip.disabled = loading;
    });
    answerCard.setAttribute("aria-busy", String(loading));
    buttonText.textContent = loading ? "Генерирую ответ…" : "Спросить эксперта";
}

// Отправляем вопрос в уже существующий endpoint POST /ask.
form.addEventListener("submit", async (event) => {
    event.preventDefault();
    const question = questionInput.value.trim();

    if (!question) {
        answerText.dataset.state = "error";
        answerText.textContent = "Введи вопрос перед отправкой.";
        answerVersion.hidden = true;
        questionInput.focus();
        return;
    }

    setLoading(true);
    answerVersion.hidden = true;
    answerText.dataset.state = "loading";
    answerText.textContent = "Модель обрабатывает вопрос. Подожди немного…";

    try {
        const response = await fetch("/ask", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ question }),
        });

        if (!response.ok) {
            throw new Error(
                response.status === 422
                    ? "Проверь вопрос и попробуй ещё раз."
                    : "Не удалось получить ответ. Проверь, что Ollama запущена, и попробуй ещё раз."
            );
        }

        const data = await response.json();

        if (!data || typeof data.answer !== "string" || !data.answer.trim()) {
            throw new Error("API не вернул текст ответа. Попробуй ещё раз.");
        }

        // Используем textContent, чтобы отображать текст модели без HTML.
        answerText.dataset.state = "success";
        answerText.textContent = data.answer;

        if (data.version) {
            answerVersion.textContent = "Версия модели: " + data.version;
            answerVersion.hidden = false;
        }
    } catch (error) {
        answerText.dataset.state = "error";
        if (error instanceof TypeError) {
            answerText.textContent = "Не удалось связаться с API. Проверь, что сервер запущен.";
        } else if (error instanceof SyntaxError) {
            answerText.textContent = "API вернул некорректный ответ. Попробуй ещё раз.";
        } else {
            answerText.textContent = error.message;
        }
    } finally {
        setLoading(false);
    }
});

checkHealth();
