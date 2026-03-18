
import matplotlib.pyplot as plt

def load_signal_from_txt(path):
    with open(path,"r") as file:
        content = file.read()
        values = [float(x)for x in content.strip().split()]
    return values

def signal_min(values):
    min_sig = min(values)
def signal_max(values):
    max_sig =  max(values)
def signal_avg(values):
    avg_sig = sum(values)/len(values)

def plot_signal(values):
    plt.plot(values)
    plt.show()


def main():
    values = load_signal_from_txt("ekg_signal.txt")
    print(signal_min(values))
    print(signal_max(values))
    print(signal_avg(values))
    plot_signal(values)

if __name__ == "__main__":
    main()