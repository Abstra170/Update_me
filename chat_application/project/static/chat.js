const socket = io();

let selectedUserId = null;
let selectedUserName = null;

const chatWithEl = document.getElementById("chatWith");
const messagesEl = document.getElementById("messages");
const msgInput = document.getElementById("msgInput");
const sendBtn = document.getElementById("sendBtn");

function addMessage(text, type = "other") {
  const wrapper = document.createElement("div");
  wrapper.className = "d-flex mb-2 " + (type === "me" ? "justify-content-end" : "justify-content-start");

  const bubble = document.createElement("div");
  bubble.className = "px-3 py-2 rounded-3 " + (type === "me" ? "bg-primary text-white" : "bg-white border");
  bubble.style.maxWidth = "70%";
  bubble.innerText = text;

  wrapper.appendChild(bubble);
  messagesEl.appendChild(wrapper);
  messagesEl.scrollTop = messagesEl.scrollHeight;
}

// ✅ Click friend
document.querySelectorAll(".friend-item").forEach((item) => {
  item.addEventListener("click", () => {
    selectedUserId = item.dataset.id;
    selectedUserName = item.dataset.name;

    chatWithEl.innerText = selectedUserName;

    // UI active highlight
    document.querySelectorAll(".friend-item").forEach(x => x.classList.remove("active"));
    item.classList.add("active");

    // Clear chat box for now (later we load history)
    messagesEl.innerHTML = "";
  });
});

// ✅ Send message
function sendMessage() {
  const text = msgInput.value.trim();
  if (!text) return;
  if (!selectedUserId) {
    alert("Select a friend first!");
    return;
  }

  // show in my UI instantly
  addMessage(text, "me");

  // send to server
  socket.emit("private_message", {
    receiver_id: selectedUserId,
    message: text
  });

  msgInput.value = "";
}

sendBtn.addEventListener("click", sendMessage);
msgInput.addEventListener("keydown", (e) => {
  if (e.key === "Enter") sendMessage();
});

// ✅ Receive message from server
socket.on("new_message", (data) => {
  // data: {sender_id, message}
  // Show message only if chatting with that sender
  if (selectedUserId && String(data.sender_id) === String(selectedUserId)) {
    addMessage(data.message, "other");
  } else {
    // Optional: show a small alert/unread indicator later
    console.log("Message from other user:", data);
  }
});
