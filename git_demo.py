import streamlit as st

st.set_page_config(page_title="Git Demo", page_icon="🌿", layout="centered")

# ── Styles ────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700&family=Fira+Code&display=swap');

html, body, [class*="css"] { font-family: 'Inter', sans-serif; }

.hero {
    background: linear-gradient(135deg, #0f2027, #203a43, #2c5364);
    border-radius: 16px;
    padding: 2rem;
    text-align: center;
    color: white;
    margin-bottom: 1.5rem;
}
.hero h1 { font-size: 2.5rem; margin: 0; }
.hero p  { font-size: 1.1rem; opacity: 0.8; margin: 0.5rem 0 0; }

.cmd-card {
    background: #1e1e2e;
    border-left: 4px solid #7c3aed;
    border-radius: 8px;
    padding: 1rem 1.2rem;
    margin-bottom: 0.8rem;
    color: #cdd6f4;
    font-family: 'Fira Code', monospace;
}
.cmd-card .label {
    font-size: 0.75rem;
    color: #a6e3a1;
    font-family: 'Inter', sans-serif;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.05em;
    margin-bottom: 0.3rem;
}
.cmd-card .cmd  { font-size: 1rem; color: #cba6f7; }
.cmd-card .desc { font-size: 0.85rem; color: #bac2de; margin-top: 0.3rem; font-family: 'Inter', sans-serif; }

.stage-box {
    border-radius: 10px;
    padding: 1rem;
    text-align: center;
    font-weight: 600;
    font-size: 0.95rem;
    color: white;
}
.tip {
    background: #1e3a5f;
    border: 1px solid #3b82f6;
    border-radius: 8px;
    padding: 0.8rem 1rem;
    color: #93c5fd;
    font-size: 0.9rem;
    margin-top: 1rem;
}
</style>
""", unsafe_allow_html=True)

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <h1>🌿 Git Demo</h1>
  <p>A quick visual reference for everyday Git commands</p>
</div>
""", unsafe_allow_html=True)

# ── Sidebar – pick a topic ────────────────────────────────────────────────────
topic = st.sidebar.radio(
    "📚 Topic",
    ["🚀 Getting Started", "📸 Staging & Committing", "🌿 Branching", "🔄 Remote & Sync", "⏪ Undo Changes"],
    index=0,
)

# ── Helper ────────────────────────────────────────────────────────────────────
def card(label, cmd, desc):
    st.markdown(f"""
    <div class="cmd-card">
      <div class="label">{label}</div>
      <div class="cmd">$ {cmd}</div>
      <div class="desc">{desc}</div>
    </div>""", unsafe_allow_html=True)

# ── Pages ─────────────────────────────────────────────────────────────────────
if topic == "🚀 Getting Started":
    st.subheader("🚀 Getting Started")
    card("Initialize", "git init", "Create a new local Git repository in the current folder.")
    card("Clone", "git clone <url>", "Download an existing repository from a remote URL.")
    card("Config – Name", "git config --global user.name 'Your Name'", "Set your display name for commits.")
    card("Config – Email", "git config --global user.email 'you@example.com'", "Set your email address for commits.")
    card("Status", "git status", "Show which files are modified, staged, or untracked.")
    card("Log", "git log --oneline --graph", "View commit history as a compact graph.")

elif topic == "📸 Staging & Committing":
    st.subheader("📸 Staging & Committing")

    # Visual pipeline
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown('<div class="stage-box" style="background:#374151;">📁 Working Directory</div>', unsafe_allow_html=True)
    with col2:
        st.markdown('<div class="stage-box" style="background:#4c1d95;">📋 Staging Area</div>', unsafe_allow_html=True)
    with col3:
        st.markdown('<div class="stage-box" style="background:#065f46;">✅ Repository</div>', unsafe_allow_html=True)

    st.markdown("---")
    card("Add one file", "git add filename.py", "Move a specific file to the staging area.")
    card("Add all", "git add .", "Stage all changed files in the current directory.")
    card("Commit", 'git commit -m "your message"', "Save staged changes as a new snapshot in history.")
    card("Add + Commit", 'git commit -am "your message"', "Stage tracked files and commit in one step.")
    card("Diff staged", "git diff --staged", "Preview what is about to be committed.")

elif topic == "🌿 Branching":
    st.subheader("🌿 Branching")
    card("List branches", "git branch", "Show all local branches (* = current).")
    card("Create branch", "git branch feature/my-feature", "Create a new branch without switching to it.")
    card("Switch branch", "git switch feature/my-feature", "Move to an existing branch.")
    card("Create & switch", "git switch -c feature/my-feature", "Create and immediately switch to a new branch.")
    card("Merge", "git merge feature/my-feature", "Merge a branch into the current branch.")
    card("Delete branch", "git branch -d feature/my-feature", "Delete a branch that has been merged.")
    card("Rebase", "git rebase main", "Replay commits on top of another branch for a clean history.")

elif topic == "🔄 Remote & Sync":
    st.subheader("🔄 Remote & Sync")
    card("Add remote", "git remote add origin <url>", "Link your local repo to a remote repository.")
    card("View remotes", "git remote -v", "List all configured remote connections.")
    card("Push", "git push origin main", "Upload local commits to the remote branch.")
    card("Pull", "git pull origin main", "Fetch and merge latest changes from the remote.")
    card("Fetch", "git fetch origin", "Download remote changes without merging them.")
    card("Push new branch", "git push -u origin feature/my-feature", "Push a new branch and set upstream tracking.")

elif topic == "⏪ Undo Changes":
    st.subheader("⏪ Undo Changes again")
    card("Discard file changes", "git restore filename.py", "Revert a file to its last committed state.")
    card("Unstage a file", "git restore --staged filename.py", "Remove a file from staging without discarding changes.")
    card("Amend last commit", 'git commit --amend -m "new message"', "Edit the most recent commit message or content.")
    card("Revert commit", "git revert <commit-hash>", "Create a new commit that undoes a previous commit (safe).")
    card("Reset (soft)", "git reset --soft HEAD~1", "Undo last commit but keep changes staged.")
    card("Reset (hard)", "git reset --hard HEAD~1", "⚠️ Permanently discard last commit and all changes.")

    st.markdown('<div class="tip">💡 <strong>Tip:</strong> Prefer <code>git revert</code> on shared branches — it keeps history intact. Use <code>git reset</code> only on local commits.</div>', unsafe_allow_html=True)

# ── Footer ────────────────────────────────────────────────────────────────────
st.markdown("---")
st.caption("🌿 Git Demo App · Built with Streamlit · Pick a topic from the sidebar to explore")
