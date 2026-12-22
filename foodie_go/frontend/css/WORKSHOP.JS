// Get HTML elements
const displayName = document.getElementById("displayName");
const profileImage = document.getElementById("profileImage");
const skillsList = document.getElementById("skillsList");

const nameInput = document.getElementById("nameInput");
const photoInput = document.getElementById("photoInput");
const skillsInput = document.getElementById("skillsInput");

// Load saved profile on page opening
window.onload = function () {

    let savedName = localStorage.getItem("name");
    let savedImage = localStorage.getItem("profileImage");
    let savedSkills = localStorage.getItem("skills");

    if (savedName) {
        displayName.innerText = savedName;
        nameInput.value = savedName;
    }

    if (savedImage) {
        profileImage.src = savedImage;
    }

    if (savedSkills) {
        skillsInput.value = savedSkills;
        updateSkills(savedSkills);
    }
};

// Save profile details
function saveProfile() {

    let name = nameInput.value.trim();
    let skills = skillsInput.value.trim();

    if (name !== "") {
        displayName.innerText = name;
        localStorage.setItem("name", name);
    }

    if (skills !== "") {
        updateSkills(skills);
        localStorage.setItem("skills", skills);
    }

    let file = photoInput.files[0];

    if (file) {

        if (!file.type.startsWith("image/")) {
            alert("Please select an image file.");
            return;
        }

        if (file.size > 2 * 1024 * 1024) {
            alert("Please select an image smaller than 2 MB.");
            return;
        }

        let reader = new FileReader();

        reader.onload = function (event) {

            profileImage.src = event.target.result;

            try {
                localStorage.setItem(
                    "profileImage",
                    event.target.result
                );
            } catch (error) {
                alert("Photo displayed, but browser storage is full.");
            }
        };

        reader.readAsDataURL(file);
    }

    alert("Profile Updated Successfully!");
}

// Display technology skills
function updateSkills(skills) {

    skillsList.innerHTML = "";

    let skillArray = skills.split(",");

    skillArray.forEach(function (skill) {

        if (skill.trim() !== "") {

            let skillBox = document.createElement("div");

            skillBox.className = "skill";
            skillBox.textContent = skill.trim();

            skillsList.appendChild(skillBox);
        }
    });
}