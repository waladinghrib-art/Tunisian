const themes = ["green", "dark", "red", "pink", "purple", "blue"];
const storageKey = "tunisian-verb-lab-theme";
const savedTheme = window.localStorage.getItem(storageKey);
const activeTheme = themes.includes(savedTheme) ? savedTheme : "dark";
const root = document.documentElement;
const picker = document.querySelector("[data-theme-picker]");
const themeColor = document.querySelector('meta[name="theme-color"]');

function applyTheme(theme) {
    root.dataset.theme = theme;
    if (themeColor) {
        themeColor.content = getComputedStyle(root).getPropertyValue("--paper").trim();
    }
}

applyTheme(activeTheme);

if (picker) {
    picker.value = activeTheme;
    picker.addEventListener("change", () => {
        const selectedTheme = picker.value;
        if (!themes.includes(selectedTheme)) {
            throw new RangeError(`Unknown theme: ${selectedTheme}`);
        }
        applyTheme(selectedTheme);
        window.localStorage.setItem(storageKey, selectedTheme);
    });
}
