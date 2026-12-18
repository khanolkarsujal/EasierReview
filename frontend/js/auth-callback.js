import { apiFetch } from "./api.js";
import { isSupabaseConfigured, supabase } from "./supabase.js";

const status = document.querySelector("[data-callback-status]");

function setStatus(text, kind = "info") {
  if (!status) return;
  status.textContent = text;
  status.dataset.kind = kind;
}

async function completeAuthentication() {
  if (!isSupabaseConfigured() || !supabase) {
    setStatus("Authentication is not configured yet. Add the Supabase public settings first.", "error");
    return;
  }

  const url = new URL(window.location.href);
  const code = url.searchParams.get("code");
  const tokenHash = url.searchParams.get("token_hash");
  const type = url.searchParams.get("type");

  if (code) {
    const { error } = await supabase.auth.exchangeCodeForSession(code);
    if (error) throw error;
  } else if (tokenHash && type) {
    const { error } = await supabase.auth.verifyOtp({ token_hash: tokenHash, type });
    if (error) throw error;
  } else {
    setStatus("No sign-in link was found in this URL. Please return to log in.", "error");
    return;
  }

  const { data } = await supabase.auth.getSession();
  const token = data.session?.access_token;

  if (!token) {
    setStatus("Signed in, but no access token was returned. Please try again.", "error");
    return;
  }

  const user = await apiFetch("/auth/me", {
    headers: { Authorization: `Bearer ${token}` },
  });

  window.history.replaceState({}, "", window.location.pathname);
  setStatus(`Signed in as ${user.email || user.id}. The dashboard is coming next.`, "success");
}

completeAuthentication().catch((error) => {
  setStatus(error?.message || "Unable to complete sign-in. Please try again.", "error");
});
