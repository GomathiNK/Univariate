class univariate():
        def quanqual(dataset):
            quan=[]
            qual=[]
            for colname in dataset.columns:
                if(dataset[colname].dtype=='O'):
                    qual.append(colname)          
                else:
                    quan.append(colname)
            return(quan,qual)