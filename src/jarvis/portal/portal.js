const form = document.querySelector("#chat-form");
const input = document.querySelector("#message");
const sendButton = document.querySelector("#send-button");
const messages = document.querySelector("#messages");
const chatHistory = document.querySelector(".chat-history");
const welcome = document.querySelector("#welcome");
const threadId = crypto.randomUUID ();

let busy = false;
let awaitingApproval = false;
let progressTimer = null;

const serviceLogoFiles = {
    Gmail: "gmail.svg",
    "Google Calendar": "google-calendar.svg",
    "Google Tasks": "google-tasks.svg",
    Weather: "weather.svg",
    Wikipedia: "wikipedia.svg",
    "Web search": "duckduckgo.svg",
    Context7: "context7.svg",
    GitHub: "github.svg",
    Memory: "memory.svg",
    Filesystem: "filesystem.svg",
    Playwright: "playwright.svg",
    "Sequential thinking": "sequential-thinking.svg"
};

function createServiceLogo (service) {
    const file = serviceLogoFiles [service];
    const logo = document.createElement (file ? "img" : "span");

    logo.className = "service-logo";
    logo.setAttribute ("aria-hidden", "true");

    if (logo instanceof HTMLImageElement) {
        logo.src = `/assets/${file}`;
        logo.alt = "";
        logo.decoding = "async";
        logo.addEventListener ("error", () => {
            const fallback = document.createElement ("span");
            fallback.className = "service-logo-fallback";
            fallback.textContent = service.slice (0, 1).toUpperCase ();
            logo.replaceWith (fallback);
        }, { once: true });
    } else {
        logo.classList.add ("service-logo-fallback");
        logo.textContent = service.slice (0, 1).toUpperCase ();
    }

    return logo;
}

function updateSendButton () {
    sendButton.disabled = (
        busy
        || awaitingApproval
        || input.value.trim ().length === 0
    );
}

function setBusy (value) {
    busy = value;
    input.disabled = value || awaitingApproval;
    updateSendButton ();

    document.querySelectorAll (".decision-button").forEach ((button) => {
        button.disabled = value;
    });
}

function addMessage (content, role, extraClass = "", renderedHtml = null) {
    const row = document.createElement ("div");
    const message = document.createElement ("div");

    row.className = `message-row ${role}-row`;
    message.className = `${role}-message ${extraClass}`.trim ();

    if (role === "assistant" && renderedHtml) {
        message.classList.add ("markdown");
        // The backend renders and sanitizes Markdown before returning this HTML.
        message.innerHTML = renderedHtml;
    } else {
        message.textContent = content;
    }

    row.append (message);
    messages.append (row);
    chatHistory.scrollTop = chatHistory.scrollHeight;
}

function startProgress () {
    const row = document.createElement ("div");
    const status = document.createElement ("div");

    row.className = "message-row assistant-row";
    status.className = "assistant-message progress-message";
    status.setAttribute ("role", "status");
    status.textContent = "Thinking...";
    row.append (status);
    messages.append (row);
    chatHistory.scrollTop = chatHistory.scrollHeight;

    const updateStatus = async () => {
        try {
            const response = await fetch (
                `/api/progress/${threadId}`
            );
            const result = await response.json ();

            if (!response.ok) {
                throw new Error (
                    result.detail || "Progress is temporarily unavailable."
                );
            }

            if (result.status) {
                status.textContent = result.status;
            }
        } catch (error) {
            status.textContent = `Still waiting for Jarvis: ${error.message}`;
        }
    };

    updateStatus ();
    progressTimer = window.setInterval (updateStatus, 500);

    return () => {
        window.clearInterval (progressTimer);
        progressTimer = null;
        row.remove ();
    };
}

function addApprovalRequest (requests) {
    awaitingApproval = true;
    input.disabled = true;
    updateSendButton ();

    const row = document.createElement ("div");
    const panel = document.createElement ("section");
    const choices = Array (requests.length).fill (null);

    row.className = "message-row approval-row";
    panel.className = "tool-approval-list";

    requests.forEach ((request, index) => {
        const approvalRequest = document.createElement ("section");
        const header = document.createElement ("div");
        const servicePrompt = document.createElement ("h3");
        const content = document.createElement ("div");
        const details = document.createElement ("details");
        const detailsSummary = document.createElement ("summary");
        const toolName = document.createElement ("p");
        const args = document.createElement ("pre");
        const serviceLogo = createServiceLogo (request.service);
        const controls = document.createElement ("div");
        const approve = document.createElement ("button");
        const reject = document.createElement ("button");

        approvalRequest.className = "approval-request";
        header.className = "approval-header";
        servicePrompt.className = "service-prompt";
        servicePrompt.textContent = (
            `Allow Jarvis to use ${request.service}?`
        );
        content.className = "approval-content";
        details.className = "tool-details";
        detailsSummary.textContent = "See details";
        toolName.className = "tool-name";
        toolName.textContent = request.name;
        args.className = "tool-arguments";
        args.textContent = JSON.stringify (request.args, null, 2);
        controls.className = "decision-buttons";
        details.append (detailsSummary, toolName, args);

        for (const [button, decision, label] of [
            [approve, "approve", "Allow"],
            [reject, "reject", "Deny"]
        ]) {
            button.className = "decision-button";
            button.type = "button";
            button.textContent = label;
            button.setAttribute (
                "aria-label",
                `${label} request to use ${request.service}`
            );
            button.addEventListener ("click", () => {
                choices [index] = decision;
                approve.classList.toggle (
                    "selected-approve",
                    decision === "approve"
                );
                reject.classList.toggle (
                    "selected-reject",
                    decision === "reject"
                );
                if (choices.every (Boolean)) {
                    submitApprovals (choices, row);
                }
            });
        }

        controls.append (approve, reject);
        header.append (servicePrompt);
        content.append (serviceLogo, controls);
        approvalRequest.append (header, content, details);
        panel.append (approvalRequest);
    });

    row.append (panel);
    messages.append (row);
    chatHistory.scrollTop = chatHistory.scrollHeight;
}

async function postJson (path, body) {
    const response = await fetch (path, {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify (body)
    });
    const result = await response.json ();

    if (!response.ok) {
        throw new Error (result.detail || "Jarvis could not complete the request.");
    }

    return result;
}

function handleResult (result) {
    if (result.status === "approval_required") {
        addApprovalRequest (result.requests);
        return;
    }

    awaitingApproval = false;
    input.disabled = false;

    if (result.response) {
        addMessage (
            result.response,
            "assistant",
            "",
            result.response_html
        );
    }
}

async function submitApprovals (choices, row) {
    setBusy (true);
    const clearProgress = startProgress ();

    try {
        const result = await postJson ("/api/approval", {
            thread_id: threadId,
            decisions: choices.map ((type) => ({
                type
            }))
        });

        clearProgress ();
        row.remove ();
        awaitingApproval = false;
        input.disabled = false;
        handleResult (result);
    } catch (error) {
        addMessage (
            `Approval could not be submitted: ${error.message}`,
            "assistant",
            "error"
        );
        row.querySelectorAll (".decision-button").forEach ((button) => {
            button.disabled = false;
        });
    } finally {
        clearProgress ();
        setBusy (false);
        updateSendButton ();
    }
}

input.addEventListener ("input", updateSendButton);

input.addEventListener ("keydown", (event) => {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault ();

        if (!sendButton.disabled) {
            form.requestSubmit ();
        }
    }
});

form.addEventListener ("submit", async (event) => {
    event.preventDefault ();

    const content = input.value.trim ();

    if (!content || busy || awaitingApproval) {
        return;
    }

    welcome.hidden = true;
    chatHistory.classList.add ("has-messages");
    addMessage (content, "user");
    input.value = "";
    setBusy (true);
    const clearProgress = startProgress ();

    try {
        const result = await postJson ("/api/chat", {
            thread_id: threadId,
            message: content
        });
        clearProgress ();
        handleResult (result);
    } catch (error) {
        clearProgress ();
        addMessage (
            `Request failed: ${error.message}`,
            "assistant",
            "error"
        );
    } finally {
        clearProgress ();
        setBusy (false);
        updateSendButton ();

        if (!awaitingApproval) {
            input.focus ();
        }
    }
});

document.querySelectorAll ("[data-prompt]").forEach ((suggestion) => {
    suggestion.addEventListener ("click", () => {
        input.value = suggestion.dataset.prompt;
        updateSendButton ();
        input.focus ();
    });
});

