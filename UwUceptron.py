import os
import string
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


def teach(training_data: [], Uwuceptron: Perceptron):
    for vector in training_data:
        Uwuceptron.learn(vector[:-1], vector[-1])

def check_accuracy(test_data: [], Uwuceptron: Perceptron):
    correct = 0
    for vector in test_data:
        if Uwuceptron.classify(vector[:-1]) == vector[-1]:
            print("Predicted answer: " + str(Uwuceptron.classify(vector[:-1])) + "\n Correct answer: " + str(vector[-1]))
            print("My prediction is correct! ✧｡٩(ˊᗜˋ )و✧*｡", end='\n\n')
            correct += 1


    print("Accuracy:", correct / len(test_data) * 100)



def read_valid_file():
    data = []
    while file := input("Enter data file (or press Enter to quit): "):
        try:
            if not file.endswith(".txt"):
                file += ".txt"

            with open(file, "r") as f:
                for line in f:
                    try:
                        data.append([float(x) for x in line.strip().split(",")[:-1]] + [1 if line.strip().split(',')[-1] == 'Iris-setosa' else 0])
                    except ValueError:
                        continue
            break
        except (FileNotFoundError, PermissionError):
            print("Try another file.")
            continue
        except Exception as e:
            print(e)
    return data




def main():
    data = read_valid_file()
    atributecount = len(data[0])-1
    data.pop(0)

    shuffle(data)
    uwuceptron = Perceptron(atributecount, 5)

    teach(data[0:int(0.6 * len(data))], uwuceptron)
    check_accuracy(data[int(0.6 * len(data)):], uwuceptron)




if __name__ == '__main__':
    main()