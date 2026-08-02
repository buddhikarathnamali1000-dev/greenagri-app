import os
from flask import Flask

app = Flask(__name__)


@app.route("/")
def index():
    return """
    <!DOCTYPE html>
    <html lang="si">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Green Agri Portal - LMS</title>
        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
        <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
        <style>
            body { background-color: #eef5ee; font-family: 'Segoe UI', sans-serif; }
            .auth-card, .dashboard-card { max-width: 850px; margin: 20px auto; border-radius: 20px; border: none; box-shadow: 0 8px 20px rgba(0,0,0,0.1); }
            .auth-card { max-width: 450px; }
            .btn-agri { background-color: #2e7d32; color: white; font-weight: bold; border-radius: 10px; }
            .btn-agri:hover { background-color: #1b5e20; color: white; }
            .nav-tabs .nav-link { color: #2e7d32; font-weight: bold; }
            .nav-tabs .nav-link.active { background-color: #2e7d32; color: white; border-radius: 8px 8px 0 0; }
            .header-video-box { position: relative; width: 100%; height: 220px; border-radius: 15px; overflow: hidden; background-color: #000; }
            .header-video-box iframe { width: 100%; height: 100%; border: none; }
            .video-container { position: relative; padding-bottom: 56.25%; height: 0; overflow: hidden; border-radius: 12px; }
            .video-container iframe { position: absolute; top: 0; left: 0; width: 100%; height: 100%; }
        </style>
    </head>
    <body>

        <div class="container">
            <div id="defaultLogo" class="text-center mt-3 text-success">
                <h1 class="fw-bold">🌱 GREEN AGRI</h1>
                <p class="text-muted">අ.පො.ස. (සා/පෙළ) කෘෂිකාර්මික හා ආහාර තාක්ෂණික අධ්‍යාපනික එකමුතුව</p>
            </div>

            <!-- Login / Register Section -->
            <div id="authSection" class="card auth-card p-4 bg-white">
                <ul class="nav nav-pills nav-justified mb-3">
                    <li class="nav-item">
                        <button class="nav-link active fw-bold" id="pills-login-tab" onclick="showLogin()">Login (ID එකෙන්)</button>
                    </li>
                    <li class="nav-item">
                        <button class="nav-link fw-bold" id="pills-reg-tab" onclick="showRegister()">Register වන්න</button>
                    </li>
                </ul>

                <div id="loginForm">
                    <h5 class="text-center text-success fw-bold my-3">Student Login</h5>
                    <div class="mb-3">
                        <label class="form-label font-weight-bold">Student ID එක ඇතුළත් කරන්න:</label>
                        <input type="text" id="login_id" class="form-control" placeholder="උදා: 1">
                    </div>
                    <button onclick="loginUser()" class="btn btn-agri w-100 py-2">Login වන්න 🚀</button>
                    <div id="loginError" class="text-danger mt-2 text-center d-none">මෙම ID එක පද්ධතියේ නැත!</div>
                </div>

                <div id="registerForm" class="d-none">
                    <h5 class="text-center text-success fw-bold my-3">නව ශිෂ්‍ය ලියාපදිංචිය</h5>
                    <div class="mb-3">
                        <label class="form-label">සම්පූර්ණ නම:</label>
                        <input type="text" id="reg_name" class="form-control" placeholder="ඔබගේ නම">
                    </div>
                    <div class="mb-3">
                        <label class="form-label">Email ලිපිනය:</label>
                        <input type="email" id="reg_email" class="form-control" placeholder="name@gmail.com">
                    </div>
                    <div class="mb-3">
                        <label class="form-label">දුරකථන අංකය:</label>
                        <input type="tel" id="reg_phone" class="form-control" placeholder="07XXXXXXXX">
                    </div>
                    <button onclick="registerUser()" class="btn btn-agri w-100 py-2">Register වන්න</button>
                </div>
            </div>

            <!-- Student Dashboard -->
            <div id="dashboardSection" class="card dashboard-card p-4 bg-white d-none">
                <div class="header-video-box mb-3">
                    <iframe src="https://www.youtube.com/embed/f4KNce19zSQ?autoplay=1&mute=1&loop=1&playlist=f4KNce19zSQ" allow="autoplay" allowfullscreen></iframe>
                </div>

                <div class="d-flex justify-content-between align-items-center mb-3">
                    <div>
                        <h4 id="greetingText" class="fw-bold text-success mb-0"></h4>
                        <small class="text-muted">Student ID: <b id="displayID" class="text-dark"></b> | Email: <b id="displayEmail" class="text-dark"></b></small>
                    </div>
                    <div>
                        <button onclick="accessTeacherAdmin()" class="btn btn-sm btn-warning fw-bold me-1"><i class="fas fa-user-shield"></i> Teacher Panel</button>
                        <button onclick="logout()" class="btn btn-sm btn-outline-danger"><i class="fas fa-sign-out-alt"></i> Logout</button>
                    </div>
                </div>

                <hr>

                <!-- Navigation Tabs -->
                <ul class="nav nav-tabs nav-justified" id="lmsTabs" role="tablist">
                    <li class="nav-item"><button class="nav-link active" data-bs-toggle="tab" data-bs-target="#homeTabContent"><i class="fas fa-home"></i> Home</button></li>
                    <li class="nav-item"><button class="nav-link" data-bs-toggle="tab" data-bs-target="#pdfTabContent"><i class="fas fa-file-pdf"></i> PDF Notes</button></li>
                    <li class="nav-item"><button class="nav-link" data-bs-toggle="tab" data-bs-target="#recTabContent"><i class="fas fa-video"></i> Recordings</button></li>
                    <li class="nav-item"><button class="nav-link" data-bs-toggle="tab" data-bs-target="#targetTabContent"><i class="fas fa-tasks"></i> Targets & Photos</button></li>
                    <li class="nav-item"><button class="nav-link" data-bs-toggle="tab" data-bs-target="#infoTabContent"><i class="fas fa-link"></i> Zoom & Links</button></li>
                </ul>

                <div class="tab-content mt-3">
                    <!-- Home -->
                    <div class="tab-pane fade show active p-2" id="homeTabContent">
                        <div class="alert alert-success border-0 shadow-sm mb-3">
                            <h4 class="fw-bold">🌾 Green Agri වෙත සාදරයෙන් පිළිගනිමු!</h4>
                            <p class="mb-0">කෘෂිකාර්මික හා ආහාර තාක්ෂණික අධ්‍යාපනික එකමුතුව.</p>
                        </div>
                    </div>

                    <!-- PDF Notes Tab -->
                    <div class="tab-pane fade p-2" id="pdfTabContent">
                        <h5 class="text-success fw-bold mb-3"><i class="fas fa-file-pdf"></i> PDF සටහන් එකතුව</h5>
                        <div id="pdfListDisplay" class="list-group">
                            <p class="text-muted text-center py-3">තවම PDF කිසිවක් එක්කර නොමැත.</p>
                        </div>
                    </div>

                    <!-- Recordings Tab -->
                    <div class="tab-pane fade p-2" id="recTabContent">
                        <h5 class="text-success fw-bold mb-3"><i class="fas fa-video"></i> Recorded Classes (පසුගිය පන්ති වීඩියෝ)</h5>
                        <div id="recListDisplay">
                            <p class="text-muted text-center py-3">තවම වීඩියෝ කිසිවක් එක්කර නොමැත.</p>
                        </div>
                    </div>

                    <!-- Targets & Photos Tab -->
                    <div class="tab-pane fade p-2" id="targetTabContent">
                        <h5 class="text-success fw-bold mb-3"><i class="fas fa-images"></i> Weekly Targets & Photos</h5>
                        <div id="targetListDisplay" class="row g-3">
                            <p class="text-muted text-center py-3">තවම Photos / Targets කිසිවක් එක්කර නොමැත.</p>
                        </div>
                    </div>

                    <!-- Zoom & Links Tab -->
                    <div class="tab-pane fade p-2" id="infoTabContent">
                        <h5 class="text-success fw-bold mb-3"><i class="fas fa-link"></i> Zoom Links & Official Links</h5>
                        <div id="linkListDisplay" class="list-group mb-3">
                            <p class="text-muted text-center py-3">තවම Links කිසිවක් එක්කර නොමැත.</p>
                        </div>
                    </div>
                </div>
            </div>

            <!-- Secured Teacher Admin Panel -->
            <div id="teacherAdminSection" class="card dashboard-card p-4 bg-white d-none border-success">
                <div class="d-flex justify-content-between align-items-center mb-3">
                    <h4 class="text-success fw-bold mb-0"><i class="fas fa-user-shield"></i> Teacher Control Panel</h4>
                    <button onclick="closeTeacherAdmin()" class="btn btn-sm btn-outline-secondary">Close Panel ✖</button>
                </div>
                <hr>

                <div class="row g-3">
                    <!-- Upload PDF -->
                    <div class="col-md-6">
                        <div class="card p-3 bg-light border-0 shadow-sm h-100">
                            <h6 class="fw-bold text-success"><i class="fas fa-file-pdf"></i> PDF Upload / Add Link</h6>
                            <input type="text" id="pdfTitleInput" class="form-control form-control-sm mb-2" placeholder="PDF මාතෘකාව">
                            <input type="text" id="pdfUrlInput" class="form-control form-control-sm mb-2" placeholder="PDF URL (Google Drive / Direct Link)">
                            <button onclick="addPDFItem()" class="btn btn-sm btn-success fw-bold">PDF එකක් එක් කරන්න</button>
                        </div>
                    </div>

                    <!-- Upload Recording -->
                    <div class="col-md-6">
                        <div class="card p-3 bg-light border-0 shadow-sm h-100">
                            <h6 class="fw-bold text-success"><i class="fas fa-video"></i> Video Recording Add</h6>
                            <input type="text" id="recTitleInput" class="form-control form-control-sm mb-2" placeholder="වීඩියෝ මාතෘකාව">
                            <input type="text" id="recUrlInput" class="form-control form-control-sm mb-2" placeholder="YouTube Embed URL (උදා: https://www.youtube.com/embed/...)">
                            <button onclick="addRecItem()" class="btn btn-sm btn-success fw-bold">Recording එකක් එක් කරන්න</button>
                        </div>
                    </div>

                    <!-- Upload Photo / Target -->
                    <div class="col-md-6">
                        <div class="card p-3 bg-light border-0 shadow-sm h-100">
                            <h6 class="fw-bold text-success"><i class="fas fa-image"></i> Photo / Target Upload</h6>
                            <input type="text" id="photoTitleInput" class="form-control form-control-sm mb-2" placeholder="Photo මාතෘකාව / විස්තරය">
                            <input type="text" id="photoUrlInput" class="form-control form-control-sm mb-2" placeholder="Photo URL එක">
                            <button onclick="addPhotoItem()" class="btn btn-sm btn-success fw-bold">Photo එකක් එක් කරන්න</button>
                        </div>
                    </div>

                    <!-- Upload Zoom / Link -->
                    <div class="col-md-6">
                        <div class="card p-3 bg-light border-0 shadow-sm h-100">
                            <h6 class="fw-bold text-success"><i class="fas fa-link"></i> Zoom / Link Add</h6>
                            <input type="text" id="linkTitleInput" class="form-control form-control-sm mb-2" placeholder="Link මාතෘකාව (උදා: අද දින Zoom Class එක)">
                            <input type="text" id="linkUrlInput" class="form-control form-control-sm mb-2" placeholder="Zoom / Web Link එක">
                            <button onclick="addLinkItem()" class="btn btn-sm btn-success fw-bold">Link එකක් එක් කරන්න</button>
                        </div>
                    </div>
                </div>
            </div>

        </div>

        <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
        <script>
            let currentStudentID = "";

            window.onload = function() {
                let savedID = localStorage.getItem("greenagri_current_user");
                if (savedID) {
                    let users = JSON.parse(localStorage.getItem("greenagri_users") || "{}");
                    if (users[savedID]) {
                        showDashboard(users[savedID].name, savedID, users[savedID].email);
                    }
                }
            };

            function showLogin() {
                document.getElementById('loginForm').classList.remove('d-none');
                document.getElementById('registerForm').classList.add('d-none');
                document.getElementById('pills-login-tab').classList.add('active');
                document.getElementById('pills-reg-tab').classList.remove('active');
            }

            function showRegister() {
                document.getElementById('registerForm').classList.remove('d-none');
                document.getElementById('loginForm').classList.add('d-none');
                document.getElementById('pills-reg-tab').classList.add('active');
                document.getElementById('pills-login-tab').classList.remove('active');
            }

            function registerUser() {
                let name = document.getElementById('reg_name').value.trim();
                let email = document.getElementById('reg_email').value.trim();
                let phone = document.getElementById('reg_phone').value.trim();

                if(!name || !email || !phone) {
                    alert("කරුණාකර සියලු විස්තර පුරවන්න!");
                    return;
                }

                let users = JSON.parse(localStorage.getItem("greenagri_users") || "{}");
                let lastID = parseInt(localStorage.getItem("greenagri_last_id") || "0");
                
                let newID = (lastID + 1).toString();
                
                users[newID] = { name: name, email: email, phone: phone };
                
                localStorage.setItem("greenagri_users", JSON.stringify(users));
                localStorage.setItem("greenagri_last_id", newID);
                localStorage.setItem("greenagri_current_user", newID);

                alert("ලියාපදිංචිය සාර්ථකයි! ඔබගේ Student ID එක: " + newID);
                showDashboard(name, newID, email);
            }

            function loginUser() {
                let inputID = document.getElementById('login_id').value.trim();
                let users = JSON.parse(localStorage.getItem("greenagri_users") || "{}");

                if (users[inputID]) {
                    localStorage.setItem("greenagri_current_user", inputID);
                    showDashboard(users[inputID].name, inputID, users[inputID].email);
                } else {
                    document.getElementById('loginError').classList.remove('d-none');
                }
            }

            function showDashboard(name, id, email) {
                currentStudentID = id;
                document.getElementById('defaultLogo').classList.add('d-none');
                document.getElementById('authSection').classList.add('d-none');
                document.getElementById('dashboardSection').classList.remove('d-none');
                document.getElementById('displayID').innerText = id;
                document.getElementById('displayEmail').innerText = email;

                let hours = new Date().getHours();
                let greeting = "";
                if (hours >= 4 && hours < 12) greeting = "Good Morning, " + name + "! 🌅";
                else if (hours >= 12 && hours < 17) greeting = "Good Afternoon, " + name + "! ☀️";
                else if (hours >= 17 && hours < 22) greeting = "Good Evening, " + name + "! 🌆";
                else greeting = "Good Night, " + name + "! 🌙";

                document.getElementById('greetingText').innerText = greeting;
                loadAllContent();
            }

            /* --- Protected Teacher Admin Panel --- */
            function accessTeacherAdmin() {
                let password = prompt("Teacher Control Panel එකට ඇතුළු වීමට Password එක ලබාදෙන්න:");
                if (password === "1") {
                    document.getElementById('teacherAdminSection').classList.remove('d-none');
                    window.scrollTo(0, document.body.scrollHeight);
                } else if (password !== null) {
                    alert("වැරදි Password එකක්! ඔබට Teacher Panel එකට ඇතුළු විය නොහැක.");
                }
            }

            function closeTeacherAdmin() {
                document.getElementById('teacherAdminSection').classList.add('d-none');
            }

            /* --- Data Management Functions --- */
            function addPDFItem() {
                let title = document.getElementById('pdfTitleInput').value.trim();
                let url = document.getElementById('pdfUrlInput').value.trim();
                if (!title || !url) return alert("මාතෘකාව සහ Link එක ලබාදෙන්න!");

                let items = JSON.parse(localStorage.getItem("ga_pdfs") || "[]");
                items.push({ title: title, url: url });
                localStorage.setItem("ga_pdfs", JSON.stringify(items));
                alert("PDF එක සාර්ථකව එක් විය!");
                loadAllContent();
            }

            function addRecItem() {
                let title = document.getElementById('recTitleInput').value.trim();
                let url = document.getElementById('recUrlInput').value.trim();
                if (!title || !url) return alert("මාතෘකාව සහ Embed URL එක ලබාදෙන්න!");

                let items = JSON.parse(localStorage.getItem("ga_recs") || "[]");
                items.push({ title: title, url: url });
                localStorage.setItem("ga_recs", JSON.stringify(items));
                alert("Recording එක සාර්ථකව එක් විය!");
                loadAllContent();
            }

            function addPhotoItem() {
                let title = document.getElementById('photoTitleInput').value.trim();
                let url = document.getElementById('photoUrlInput').value.trim();
                if (!title || !url) return alert("මාතෘකාව සහ Photo URL එක ලබාදෙන්න!");

                let items = JSON.parse(localStorage.getItem("ga_photos") || "[]");
                items.push({ title: title, url: url });
                localStorage.setItem("ga_photos", JSON.stringify(items));
                alert("Photo එක සාර්ථකව එක් විය!");
                loadAllContent();
            }

            function addLinkItem() {
                let title = document.getElementById('linkTitleInput').value.trim();
                let url = document.getElementById('linkUrlInput').value.trim();
                if (!title || !url) return alert("මාතෘකාව සහ Link එක ලබාදෙන්න!");

                let items = JSON.parse(localStorage.getItem("ga_links") || "[]");
                items.push({ title: title, url: url });
                localStorage.setItem("ga_links", JSON.stringify(items));
                alert("Link එක සාර්ථකව එක් විය!");
                loadAllContent();
            }

            function loadAllContent() {
                // PDFs
                 pdfs = JSON.parse(localStorage.getItem("ga_pdfs") || "[]");
                    // PDFs
                let pdfs = JSON.parse(localStorage.getItem("ga_pdfs") || "[]");
                let pdfHTML = "";
                pdfs.forEach(p => {
                    pdfHTML += `<a href="${p.url}" target="_blank" class="list-group-item list-group-item-action d-flex justify-content-between align-items-center mb-2 rounded border-0 shadow-sm">
                        <div><h6 class="fw-bold mb-1 text-dark"><i class="fas fa-file-pdf text-danger me-2"></i> ${p.title}</h6></div>
                        <span class="btn btn-sm btn-outline-success"><i class="fas fa-download"></i> Open / Download</span>
                    </a>`;
                });
                if (pdfHTML) document.getElementById('pdfListDisplay').innerHTML = pdfHTML;

                // Recordings
                let recs = JSON.parse(localStorage.getItem("ga_recs") || "[]");
                let recHTML = "";
                recs.forEach(r => {
                    recHTML += `<div class="card p-3 mb-3 border-0 shadow-sm">
                        <h6 class="fw-bold text-dark"><i class="fas fa-play-circle text-danger me-1"></i> ${r.title}</h6>
                        <div class="video-container my-2"><iframe src="${r.url}" allowfullscreen></iframe></div>
                    </div>`;
                });
                if (recHTML) document.getElementById('recListDisplay').innerHTML = recHTML;

                // Photos
                let photos = JSON.parse(localStorage.getItem("ga_photos") || "[]");
                let photoHTML = "";
                photos.forEach(ph => {
                    photoHTML += `<div class="col-md-6"><div class="card p-2 border-0 shadow-sm text-center">
                        <img src="${ph.url}" class="img-fluid rounded mb-2" style="max-height: 300px; object-fit: contain;">
                        <h6 class="fw-bold text-dark mb-0">${ph.title}</h6>
                    </div></div>`;
                });
                if (photoHTML) document.getElementById('targetListDisplay').innerHTML = photoHTML;

                // Links
                let links = JSON.parse(localStorage.getItem("ga_links") || "[]");
                let linkHTML = "";
                links.forEach(l => {
                    linkHTML += `<a href="${l.url}" target="_blank" class="list-group-item list-group-item-action fw-bold text-primary mb-2 rounded border-0 shadow-sm">
                        <i class="fas fa-video me-2 text-danger"></i> ${l.title}
                    </a>`;
                });
                if (linkHTML) document.getElementById('linkListDisplay').innerHTML = linkHTML;
            }

            function logout() {
                localStorage.removeItem("greenagri_current_user");
                location.reload();
            }
        </script>
    </body>
    </html>
    """


if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
  
