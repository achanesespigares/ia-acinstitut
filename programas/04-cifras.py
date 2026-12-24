from sklearn.datasets import load_digits
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPClassifier

cifras = load_digits()
ve, aparte, sabe, examen = train_test_split(
    cifras.data / 16, cifras.target, test_size=360, random_state=0)

red = MLPClassifier(hidden_layer_sizes=(16,), max_iter=3000, random_state=0)
red.fit(ve, sabe)
print("lo que ha visto:", round(red.score(ve, sabe), 3))
print("lo que no:      ", round(red.score(aparte, examen), 3))
