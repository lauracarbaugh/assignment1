import argparse
from collections import Counter
from matplotlib import pyplot as plt


def get_ranks_and_frequencies(infile):
    """Produces a list of rank, frequency pairs for each word in a text file
    :param infile: a text file
    :return: a list containing rank, frequency pairs for each word
    """
    with open(infile) as f:
        contents = f.read()
    c = Counter(contents.split())
    # TODO: create a list called ranks_and_frequencies that stores (rank,
    # frequency) pairs for each word in the file
    ranks_and_frequencies = []
    for rank, (word, frequency) in enumerate(c.most_common(), start=1):
        ranks_and_frequencies.append((rank, frequency))
    return ranks_and_frequencies



def plot(infile):
    """
    Plots rank and frequency pairs to demonstrate Zipf's Law
    :param infile: a text file
    :return: None, produces a matplotlib plot
    """
    ranks_and_frequencies = get_ranks_and_frequencies(infile)

    # TODO: use the (rank, frequency) pairs to plot the data
    # and use a log scale on both axes
    # You will display the plot using plt.show(), which is already written
    rank, frequency = zip(*ranks_and_frequencies)
    plt.plot(rank, frequency)
    plt.xscale('log')
    plt.yscale('log')
    plt.title("Laura Carbaugh")
    plt.xlabel("Rank")
    plt.ylabel("Frequency")
    plt.savefig("graph.png")
    plt.show()
    # Problem 3C: The shape of the graph is a roughly negative, linear
    # relationship between the rank and frequency of words in Pride and Prejudice
    # on a log-log scale. The graph shows that words with lower ranks have higher
    # frequencies, so we can see that there are a few words used very often, and
    # then there are many other words that appear in the novel not as frequently.

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='Constructs a curve '
                                                 'demonstrating Zipf\'s Law '
                                                 'by plotting a rank, '
                                                 'frequency plot.')
    parser.add_argument('--path', type=str, required=True, help='Path to file')
    args = parser.parse_args()
    plot(args.path)
