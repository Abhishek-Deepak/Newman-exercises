# lIST AND ARRAYS
## lISTS
- sum(r) gives sum of elements of list r
- elements of r can be "called" via r[0], r[1] and so on (integer refers to which element needs to be called)
- max(),min() and len() tell us the maximum value , minimum value and number of elements respectfully
- r.append() adds an element to the BACK of the list (itll be the new last element)
- r=[ ] creates an empty list, to which we can add elements as needed via r.append()
- to REMOVE an element we use r.pop(n) {n refers to the element number you want removed}. Incase no element is mentioned it removes the last elemetn

## ARRAYS
- number of elements are fixed (elements cant be added or removed). Elements must be of the same type (integer, float, complex)
- Arrays are multidimensional (i.e we can have a grid of them) and they also behave similar to matrices. They also work much faster than lists
- The functions required to create and operate arrays are found in numpy 

```python
from numpy import zeros
a=zeros([m,n],float)
print(a)
```

- Replace m,n with integer numbers for rows and columns respectfully...Gives us a 3x4 matrix with all elements as zero

``` python
from numpy import array
r=[1.1,2,3.3]
a=array(r,float)
```
the answer to the above will be [1.1 2.0 3.3]

```python
from numpy import array
a=array([[1,2,3],[4,5,6]],int)
print(a)
```
output is the following
[[1,2,3]
[4,5,6]]

- To change any elements value we use a[0,2]=7. This would change the first rows third column element to 7 .. i.e 3 would be changed to 7

```python
from numpy import loadxt
a=loadtxt("values.txt",float)
```

basically if theres a txt document containing values this allows us to create arrays using those values

- To do arithmetic with arrays they must be of the same size (obv)
- Multiplication of arrays however doesnt behave like vector multiplication tho
``` python
a= array([1,2,3,4], float)
b= array([2,4,3,5])
print(a*b)
```
the output would come out as [2 8 9 20] (#division works in the same way as well)

- So in order to get an array we need to import dot() from numpy..its solutions are as follows...for 1 column arrays it behaves as dot product between two vectors and gives a scalar product...however for 2 or above column it behaves like matrix multiplication.

- a.size gives us the number of elements of the array and a.shape tells us the number of rows and columns

consider the following code
```python
a=array([1,1],float)
b=a
a[1]=2
print(a)
print(b)
```
the output for this will be [1,2] and [1,2]....even though b shouldve been [1,1]. This happens because b=a just changes the variable name...it doesnt create a new array (helpful incase were dealing with millions of points of data {basically huge amounts of elements in the array})

- to CREATE a copy of the array what we need to use is b = copy(a)...that creates a new array.

## SLICING
- Works with both arrays and lists.
- represented as s=r[m;n].. This creates a NEW set s that contains elements of r from the mth element all the way to (and not including) the nth element. (note that both m and n are optional.)
- r[3:] collects everything from the third element onwards
-r[3:8:2] collects every element from 3 to 8 (excluding 8) while skipping every other element (2 refers to the step value)
- for arrays it works like a[row_slice,column slice]...for example a[1:3,1:3] it will slice off the first and second row and column respectively

- range(n) gives us a list of numbers from 0 to n-1...generally expressed as rande(m,n) where it includes m but not n (like the splicing case)..steps are also allowed in range

- aranage (found in numpy) is similar to range but generates arrays instead of lists
- arange(1,8,2) gives us [1 3 5 7] and arange(1.0,8.0,2.0) gives us [1.0 3.0 5.0 7.0]

- linspace (found in numpy) generates an array with floating point numbers between limits. For example linspace(2.0, 2.8,5) it divides 2.0 and 2.8 into 5 equal parts so the outcome is [2.0 2.2 2.4 2.6 2.8]...unlike range, arangae and slice it includes the last value.
