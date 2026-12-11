import matplotlib.pyplot as plt
import matplotlib.patches as patches

fig, ax = plt.subplots(figsize=(10, 5.5), dpi=300)
ax.set_xlim(0, 10)
ax.set_ylim(0, 6)
ax.axis('off')

# Title
ax.text(5, 5.6, "PhishGuard — System Architecture & Inference Pipeline", 
        ha='center', va='center', fontsize=14, fontweight='bold', color='#0f172a')

def draw_box(x, y, w, h, title, subtitle, color, border):
    box = patches.FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.1,rounding_size=0.15",
                                 facecolor=color, edgecolor=border, linewidth=1.8)
    ax.add_patch(box)
    ax.text(x + w/2, y + h*0.64, title, ha='center', va='center', fontsize=10, fontweight='bold', color='#0f172a')
    ax.text(x + w/2, y + h*0.30, subtitle, ha='center', va='center', fontsize=8.2, color='#334155')

# Row 1: Top Flow
draw_box(0.4, 3.7, 2.3, 1.1, "1. User Input", "Target URL via Web UI\n(POST Request)", "#e0f2fe", "#0284c7")
draw_box(3.8, 3.7, 2.4, 1.1, "2. Flask Backend", "app.py Controller &\nRequest Routing", "#f1f5f9", "#475569")
draw_box(7.3, 3.7, 2.3, 1.1, "3. Feature Engine", "feature.py Extracts\n30 Numeric Signals", "#fef3c7", "#d97706")

# Row 2: Sub-modules under Feature Engine
draw_box(6.7, 1.9, 2.9, 1.1, "30 OSINT & Lexical Signals", "• URL Lexical Syntax (8)\n• WHOIS / DNS Records (6)\n• Webpage Structure & Intel (16)", "#fffbeb", "#f59e0b")

# Row 3: Bottom Flow (ML & Output)
draw_box(3.8, 0.4, 2.4, 1.1, "4. ML Inference", "Gradient Boosting (model.pkl)\nTest Accuracy: 97.42%", "#dcfce7", "#16a34a")
draw_box(0.4, 0.4, 2.3, 1.1, "5. Risk Verdict", "Safety Score (%) &\nPhishing / Safe Alert", "#fee2e2", "#dc2626")

# Arrows
arrow_kw = dict(arrowstyle="->,head_width=0.3,head_length=0.3", lw=1.8, color="#334155")
ax.annotate("", xy=(3.7, 4.25), xytext=(2.8, 4.25), arrowprops=arrow_kw)
ax.annotate("", xy=(7.2, 4.25), xytext=(6.3, 4.25), arrowprops=arrow_kw)
ax.annotate("", xy=(8.45, 3.1), xytext=(8.45, 3.6), arrowprops=arrow_kw)
ax.annotate("", xy=(6.3, 0.95), xytext=(7.8, 1.8), arrowprops=dict(arrowstyle="->,head_width=0.3,head_length=0.3", lw=1.8, color="#334155", connectionstyle="arc3,rad=-0.15"))
ax.annotate("", xy=(2.8, 0.95), xytext=(3.7, 0.95), arrowprops=arrow_kw)

plt.tight_layout()
plt.savefig("architecture_diagram.png", dpi=300, bbox_inches='tight', facecolor='white')
print("Saved architecture_diagram.png!")
