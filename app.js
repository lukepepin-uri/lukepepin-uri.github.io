import { initializeApp } from "https://www.gstatic.com/firebasejs/10.8.1/firebase-app.js";
import { getFirestore, collection, addDoc, getDocs } from "https://www.gstatic.com/firebasejs/10.8.1/firebase-firestore.js";

// TODO: Replace this with your actual Firebase config object!
// 1. Go to Firebase Console (https://console.firebase.google.com/)
// 2. Create a Project, then add a Web App
// 3. Copy the firebaseConfig object here:
const firebaseConfig = {
    apiKey: "AIzaSyDE-0WdlUsOnFo7b2ljwTvDl_wgWuVqgTQ",
    authDomain: "moty-app-99dd9.firebaseapp.com",
    projectId: "moty-app-99dd9",
    storageBucket: "moty-app-99dd9.firebasestorage.app",
    messagingSenderId: "713504149485",
    appId: "1:713504149485:web:34d31c46095320604e61e4"
  };

// Initialize Firebase (wrapped in a try-catch so the app doesn't crash if config is missing)
let db;
try {
  const app = initializeApp(firebaseConfig);
  db = getFirestore(app);
} catch (error) {
  console.warn("Firebase is not configured yet. Using mock data mode.");
}

const attendees = [
  { name: "dylan", moty: false },
  { name: "garrett", moty: false },
  { name: "jimmy", moty: false },
  { name: "joe", moty: false },
  { name: "lenny", moty: true },
  { name: "luke", moty: false },
  { name: "nick", moty: false },
  { name: "zack", moty: false }
];

let currentUser = "";

// DOM Elements
const views = {
  login: document.getElementById("login-view"),
  info: document.getElementById("info-view"),
  input: document.getElementById("input-view"),
  readonly: document.getElementById("readonly-view"),
  success: document.getElementById("success-view")
};
const loadingOverlay = document.getElementById("loading-overlay");

// View Navigation
function showView(viewName) {
  Object.values(views).forEach(v => {
    v.classList.remove("active-view");
    v.classList.add("hidden");
  });
  views[viewName].classList.remove("hidden");
  views[viewName].classList.add("active-view");
}

function showLoading(show) {
  if (show) {
    loadingOverlay.classList.remove("hidden");
  } else {
    loadingOverlay.classList.add("hidden");
  }
}

// Event Listeners
document.getElementById("login-form").addEventListener("submit", async (e) => {
  e.preventDefault();
  const rawName = document.getElementById("name-input").value.trim().toLowerCase();
  
  if (!rawName) return;
  currentUser = rawName;

  const isAttendee = attendees.some(a => a.name === rawName);

  if (isAttendee) {
    document.getElementById("welcome-name").textContent = rawName.charAt(0).toUpperCase() + rawName.slice(1);
    showView("info");
  } else {
    // Non-attendee flow
    showView("readonly");
    await loadReadonlyData();
  }
});

document.getElementById("btn-start-input").addEventListener("click", () => {
  renderAttendeeGrid();
  showView("input");
});

document.getElementById("theme-form").addEventListener("submit", async (e) => {
  e.preventDefault();
  showLoading(true);

  // Gather data
  const formData = new FormData(e.target);
  const themes = {};
  for (let [key, value] of formData.entries()) {
    themes[key] = value.trim();
  }

  const submission = {
    submittedBy: currentUser,
    timestamp: new Date().toISOString(),
    themes: themes
  };

  if (db) {
    try {
      await addDoc(collection(db, "theme_submissions"), submission);
      showView("success");
    } catch (error) {
      console.error("Error writing document: ", error);
      alert("Failed to save data. Please check Firebase configuration.");
    }
  } else {
    // Mock save
    console.log("Mock Save: ", submission);
    setTimeout(() => {
      showView("success");
    }, 1000);
  }
  
  showLoading(false);
});

// Render the grid of heads for inputs
function renderAttendeeGrid() {
  const container = document.getElementById("attendees-grid");
  container.innerHTML = "";

  attendees.forEach(a => {
    const card = document.createElement("div");
    card.className = "attendee-card";
    
    // Capitalize name
    const displayName = a.name.charAt(0).toUpperCase() + a.name.slice(1);
    const motyClass = a.moty ? "moty" : "";
    const motyBadge = a.moty ? `<span class="moty-badge">Current MOTY</span>` : "";

    card.innerHTML = `
      <div class="attendee-header">
        <img src="headshots/${a.name}.jpg" alt="${displayName}" class="avatar ${motyClass}" onerror="this.src='data:image/svg+xml;base64,PHN2ZyB4bWxucz0iaHR0cDovL3d3dy53My5vcmcvMjAwMC9zdmciIHdpZHRoPSI1MCIgaGVpZ2h0PSI1MCI+PHJlY3Qgd2lkdGg9IjUwIiBoZWlnaHQ9IjUwIiBmaWxsPSIjMzMzIi8+PHRleHQgeD0iNTAlIiB5PSI1MCUiIGFsaWdubWVudC1iYXNlbGluZT0ibWlkZGxlIiB0ZXh0LWFuY2hvcj0ibWlkZGxlIiBmaWxsPSIjZmZmIiBmb250LWZhbWlseT0ic2Fucy1zZXJpZiIgZm9udC1zaXplPSIxMiI+Tm8gSW1nPC90ZXh0Pjwvc3ZnPg=='">
        <div>
          <div class="attendee-name">${displayName}</div>
          ${motyBadge}
        </div>
      </div>
      <input type="text" name="${a.name}" class="theme-input" placeholder="Suggest a theme (optional)..." autocomplete="off">
    `;
    container.appendChild(card);
  });
}

// Fetch and display readonly data
async function loadReadonlyData() {
  showLoading(true);
  const container = document.getElementById("readonly-data-container");
  container.innerHTML = "";

  if (db) {
    try {
      const querySnapshot = await getDocs(collection(db, "theme_submissions"));
      
      if (querySnapshot.empty) {
        container.innerHTML = "<p>No themes submitted yet.</p>";
      } else {
        querySnapshot.forEach((doc) => {
          const data = doc.data();
          renderDataGroup(data, container);
        });
      }
    } catch (error) {
      console.error("Error fetching data: ", error);
      container.innerHTML = "<p>Error loading data. Check Firebase configuration.</p>";
    }
  } else {
    // Mock load
    setTimeout(() => {
      container.innerHTML = "<p>Firebase not configured. Mocking data...</p>";
      renderDataGroup({
        submittedBy: "mockuser",
        themes: { luke: "Funny Presentation", lenny: "How to stay MOTY" }
      }, container);
    }, 1000);
  }
  showLoading(false);
}

function renderDataGroup(data, container) {
  const group = document.createElement("div");
  group.className = "data-group";
  
  let html = `<h3>Submitted by: ${data.submittedBy}</h3>`;
  
  let hasThemes = false;
  for (const [person, theme] of Object.entries(data.themes)) {
    if (theme) {
      hasThemes = true;
      html += `<div class="data-item">${person.charAt(0).toUpperCase() + person.slice(1)}: <span>${theme}</span></div>`;
    }
  }

  if (!hasThemes) {
    html += `<div class="data-item">No themes suggested.</div>`;
  }
  
  group.innerHTML = html;
  container.appendChild(group);
}
