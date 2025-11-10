import matplotlib.pyplot as plt
fig, axs = plt.subplots(2, 2, figsize=(6, 4))
for ax in axs.ravel():
    ax.plot([0,1],[0,1])
    ax.set_xlabel("X label")
    ax.set_ylabel("Y label")
    ax.set_title("Title")
plt.tight_layout()   # fixes overlaps
plt.show()
