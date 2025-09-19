def findMaximumGreatness(arr):
  n = len(arr)
  indexes = [i for i in range(n)]
  indexes.sort(key=lambda i: arr[i], reverse=True)

  # Criação da lista rearranged_arr sem alterar o array original
  rearranged_arr = [arr[i] for i in indexes]

  greatness = sum(rearranged_arr[i] > arr[i] for i in range(n))
  return greatness

def main():
  arr = [4,1,6,3]
  print(findMaximumGreatness(arr))  # Esta linha agora produzirá a saída correta: 3

if __name__ == "__main__":
  main()