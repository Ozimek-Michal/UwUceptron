import os
from random import shuffle


class Perceptron:
    weight = []
    α, β = 0.2, 0.2
    threshold = 4

    def __init__(self, weightlen: int, threshold: float=1, alpha: float=0.2):
        for i in range(weightlen):
            self.weight.append(0.5)
        self.threshold = threshold
        self.α = alpha

    def classify(self, y):
        print("Classifying...(╭ರ_•́)📝")
        scalar = 0
        for i in range(0, len(self.weight)):
            scalar += self.weight[i] * y[i]

        if scalar > self.threshold:
            return 1
        else:
            return 0

    def delta(self, x, d, y):
        print("Calculating new weights...(,,¬﹏¬,,)")
        print("Old weights:" + str(self.weight) + " (¬`‸´¬)")
        a = (d - y) * self.α
        for i in range(0, len(self.weight)):
            self.weight[i] += a * x[i]
        print("New weights:" + str(self.weight) + " (ദ്ദി˙ᗜ˙)")

    def learn(self, x, d):
        while True:
            if self.classify(x) == d:
                print("My  prediction is correct! ✧｡٩(ˊᗜˋ )و✧*｡" )
                return True
            else:
                print("My prediction is... wrong??? ∘ ∘ ∘ ( °ヮ° ) ?")
                print("Learning in progress (っ- ‸ - ς)")
                self.threshold -= self.β
                self.delta(x, d, self.classify(x))


def read_valid_file(filename: str):
    if not filename.endswith(".txt") or not os.path.isfile(filename):
        return False
    else:
        return True

def teach(training_data: [], test_data: [], Uwuceptron: Perceptron):
    return





def main():
    data = []
    while read_valid_file(file := input("Enter data file: ")):
        with open(file, "r") as f:
            for line in f:
                data.append(line)
    atributecount = len(data[0].split(","))
    data.pop(0)
    for vector, i in enumerate(data):
        print(i)
    uwuceptron = Perceptron(atributecount)
    shuffle(data)
    teach(data[0:int(0.6 * len(data))], data[int(0.6 * len(data)):], uwuceptron)




if __name__ == '__main__':
    main()