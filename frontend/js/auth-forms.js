import { AUTH_CALLBACK_PATH } from "./config.js";
import { isSupabaseConfigured, supabase } from "./supabase.js";

const form = document.querySelector("[data-auth-form]");
const message = document.querySelector("[data-auth-message]");

function setMessage(text, kind = "info") {
  if (!message) return;
  message.textContent = text;
  message.dataset.kind = kind;
}

if (!form) {
  setMessage("The sign-in form could not be loaded.", "error");
} else {
  form.addEventListener("submit", async (event) => {
    event.preventDefault();

    if (!isSupabaseConfigured() || !supabase) {
      setMessage("Authentication is not configured yet. Add the Supabase public settings first.", "error");
      return;
    }

    const mode = form.dataset.authForm;
    const email = form.elements.email.value.trim();
    const password = form.elements.password.value;
    const submitButton = form.querySelector("button[type='submit']");

    if (!email || !password) {
      setMessage("Enter your email and password.", "error");
      return;
    }

    submitButton.disabled = true;
    setMessage("Working...");

    try {
      const redirectTo = `${window.location.origin}${AUTH_CALLBACK_PATH}`;

      if (mode === "signup") {
        const { data, error } = await supabase.auth.signUp({
          email,
          password,
          options: { redirectTo },
        });
        if (error) throw error;
        setMessage(
          data.session
            ? "Account created. You are signed in. The dashboard is coming next."
            : "Account created. Check your email to confirm, then return here to log in.",
          "success",
        );
      } else {
        const { error } = await supabase.auth.signInWithPassword({ email, password });
        if (error) throw error;
        setMessage("Signed in. The dashboard is coming next.", "success");
      }
    } catch (error) {
      setMessage(error?.message || "Unable to continue. Please try again.", "error");
    } finally {
      submitButton.disabled = false;
    }
  });
}
