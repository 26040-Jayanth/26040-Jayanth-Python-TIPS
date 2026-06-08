"""."""

from sklearn.datasets import load_iris


def z_std(data: list[list[int]], feat: list[str]) -> list[dict]:
    """Returns list[dict] with each sample and its defined features.

    This function obtains a 2D array with row as samples and column as features
    and returns a well defined dictionary containing the data mapped to the
    feature in each sample

    Args:
        data (list[list[int]]): 2D array containing features
        feat (list[str]): array containing the feature names

    Returns:
        list[dict]: Features mapped with z-standardized value for each sample
    """
    mean_arr = [0, 0, 0, 0]
    sigma_arr = [0, 0, 0, 0]
    for i in range(len(data)):
        mean_arr[0] += data[i][0]
        mean_arr[1] += data[i][1]
        mean_arr[2] += data[i][2]
        mean_arr[3] += data[i][3]
    mean_arr = [x / len(data) for x in mean_arr]
    for i in range(len(data)):
        sigma_arr[0] += data[i][0] - mean_arr[0]
        sigma_arr[1] += data[i][1] - mean_arr[1]
        sigma_arr[2] += data[i][2] - mean_arr[2]
        sigma_arr[3] += data[i][3] - mean_arr[3]
    sigma_arr = [((x / len(data) - 1) ** 0.5) for x in sigma_arr]
    res = {}
    for i in range(len(data)):
        res.update({feat[j]: [float(data[i][j] - mean_arr[j] / sigma_arr[j])] for j in range(len(feat))})
    return res


def create_dict(samples: list[list[int]], feat: list[str]) -> list[dict]:
    """Returns list[dict] with each sample and its defined features.

    This function obtains a 2D array with row as samples and column as features
    and returns a well defined dictionary containing the data mapped to the
    feature in each sample

    Args:
        samples (list[list[int]]): 2D array containing features
        feat (list[str]): array containing the feature names

    Returns:
        list[dict]: Features mapped with values for each sample
    """
    return [{feat[j]: float(samples[i][j])
            for j in range(4)} for i in range(len(samples))]


iris = load_iris()
data = iris.data
feature_names = iris.feature_names
output_dict = create_dict(data, feature_names)
print(output_dict)
print(z_std(data, feature_names))
