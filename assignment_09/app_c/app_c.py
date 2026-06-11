"""."""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

if __name__ == "__main__":
    df = pd.DataFrame(np.random.rand(50, 4), columns=["a", "b", "c", "d"])
    print(df.head())  # noqa: T201
    df.plot(kind="scatter", x="a", y="b")
    plt.show()
