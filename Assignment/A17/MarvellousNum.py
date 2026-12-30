def ListPrime(Arr , Alength ):

     
    isum=0

    for i in range(Alength):

        icount =0

        for j in range( 1 , Arr[i]+1 ,1):

            if(Arr[i]%j==0):
            
                icount = icount+1


        if(icount==2):
            isum = isum+Arr[i]

    return isum
            