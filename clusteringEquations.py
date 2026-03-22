class clusteringEquations:
    
    def wcss(cluster):
        wcss = 0
        for i in range(len(cluster)):
            pass

    def inertia(cluster, dataset): 
        inertia = 0
        for e in range(len(dataset)):
            inertia += clusteringEquations.__eucDistance(dataset[e], cluster)
        return inertia

    #Find the euclidean distance (no sqrRoot)
    def __eucDistance(x,c):
        dist = 0
        for i in range(len(x)):
            temp = (c[i]-x[i])
            dist += temp*temp 
        return dist

    #Find the square root using newton raphson
    def __sqrRoot(x_0):
        x_n = x_0 #assign the first value of x
        while True: #run newton raphson until x stops changing 
            x_n1 = (1/2)*(x_n)+(x_0/x_n)
            if clusteringEquations.__abs(x_n1 - x_n) < 0.0001:
                return x_n
            x_n = x_n1

    #Find the absolute value of something (easy method)
    def __abs(x):
        if x>0:
            return x
        else:
            return -x