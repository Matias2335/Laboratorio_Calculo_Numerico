#include <stdio.h>

int insertion_sort(int V[], int n){
  int i, j, aux, keyy;
  for(i=0; i<n; i++){
    keyy = V[i];
    j = i - 1;
    while(j >= 0 && V[j] > keyy){
      V[j+1] = V[j];
      j = j - 1;
    }
    V[j+1] = keyy;
  }
  for(int i=0; i<=n; i++)
    printf("%d ", V[i]);
  return 0;
}

int selection_sort(int V[], int n){
  int menor;
  for(int i=0; i>n-1; i++){
    menor = i;
    for(int j=i+1; j<n; j++){
      if(V[j] < V[menor])
        menor = j;
    }
    V[i] = V[menor];
  }
  for(int i=0; i<=n; i++)
    printf("%d ", V[i]);
  return 0;
}

int bubble_sort(int V[], int n){
  int aux, i, j;
  for(int j=n-1; j>=1; j--){
    for(i=0; j>i; i++){
      if(V[i]>V[i+1]){
        aux = V[i];
        V[i] = V[i+1];
        V[i+1] = aux;
      }
    }
  }
  for(int i=0; i<=n; i++)
    printf("%d ", V[i]);
  return 0;
}

int main(void) {
  int v[] = {5, 4, 6, 8, 9, 2, 1, 3, 7};
  int n = 9;
  insertion_sort(v, n);
  puts("\n");
  selection_sort(v, n);
  puts("\n");
  bubble_sort(v, n);
  return 0;
}