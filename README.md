# Catamount Cubs Code starter

Your coding environment for **Catamount Cubs Code**, Vermont's High School AI Coding Challenge. It's hosted by the UVM Department of Computer Science on Friday, December 11, 2026. Event page: https://go.uvm.edu/catcubscode

Everything runs in **GitHub Codespaces**, which is the VS Code editor in your web browser. You don't need to install anything, and a Chromebook works fine.

## Before the event: make your copy and test it

You need a free GitHub account (https://github.com/signup). Sign in, then:

1. At the top of this page, click **Use this template** → **Create a new repository**. Keep yourself as the owner, give it any name (for example `catcubscode`), and click **Create repository**.
2. In your new repository, click the green **Code** button → **Codespaces** tab → **Create codespace on main**. The first start takes a couple of minutes while it installs everything.
3. When the editor opens, run these four checks:
   - **Packages:** open the terminal (**Terminal → New Terminal** if it isn't already open) and run
     ```
     python setup-check/check_setup.py
     ```
     You should see `All set!`
   - **Notebook:** open `setup-check/notebook.ipynb` and run each cell. Choose **Python 3.12** if it asks for a kernel.
   - **Web app:** in the terminal, run
     ```
     streamlit run setup-check/app.py
     ```
     The app opens in a new browser tab. If it doesn't, open the **Ports** tab next to the terminal and click the globe icon on port 8501. Type your name to make sure it responds, then press **Ctrl+C** in the terminal to stop it.
   - **Copilot:** open Copilot Chat (chat icon in the sidebar) and try the prompt at the end of the notebook. Your AI credits reset on December 1, so please don't use Copilot between December 1 and the event.
4. **Stop your codespace** when you're done. Go to https://github.com/codespaces, click **…** next to it, and choose **Stop codespace**. Stopped codespaces don't use your free hours. GitHub deletes a codespace that has been stopped for 30 days, but that's fine: your repository stays, and you can make a new codespace from it on event day.

Something didn't work? If you're on a school-issued Chromebook or a device with parental controls, the network may be blocking Codespaces. See "Before the event" on the event page for instructions to share with your school's IT staff. Still stuck? Email Computer.Science@uvm.edu.

## On event day

1. Reopen your codespace from https://github.com/codespaces. If it's gone, go to your repository and click **Code** → **Codespaces** → **Create codespace on main**.
2. When the challenges are revealed, you'll get the challenge folders, each with data and starter code. Follow the instructions given at the event to add them to your codespace.
3. Pick one challenge and start building!

**On a team of two?** Share one repository. The owner goes to **Settings → Collaborators** and adds their partner, who accepts the invitation and creates their own codespace from that repository. Use the **Source Control** icon in the sidebar to commit and sync so you each get the other's changes. Both of you should still do the setup check with your own account beforehand.

## What's inside

| Path | What it is |
|---|---|
| `.devcontainer/` | Sets up the codespace: Python 3.12, the packages below, Streamlit settings, and the Python, Jupyter and Copilot extensions |
| `requirements.txt` | Python packages: pandas, NumPy, Matplotlib, scikit-learn, Streamlit, plus ipykernel for notebooks |
| `setup-check/` | The setup tests above: a check script, a notebook and a small Streamlit app |
| `challenges/` | Empty until event day |

---

### For organizers

- **Publish:** create a **public** repository on GitHub (for example `catcubscode-starter`) and push a fresh copy of this folder with its own new git history. Never push from the private event repo, because its history holds private event material. Then go to **Settings → General** and check **Template repository**.
- **Challenges:** keep them out of this repo until the reveal at 3:45 p.m., because it's public. At the reveal, publish the challenge folders, for example by making a separate challenges repo public, and tell students how to bring them into their codespace.
- **Test:** before sharing the link, test with a brand-new free GitHub account on a school-managed Chromebook. Time the first codespace start.
- **Codespaces time:** codespaces run on each student's own free monthly allowance (120 core-hours, about 60 hours on the default 2-core machine). That's far more than the event needs.
