import matplotlib.pyplot as plt

mark = [65, 45, 55, 15]
msub = ["c", "c#", "java", "python"]

plt.pie(mark, labels = msub )
plt.xlabel('mark')
plt.ylabel('subject')
plt.title("subject vs marks")

plt.show() 
