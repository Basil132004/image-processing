import numpy as np
import matplotlib.pyplot as plt
import skimage.io as skio

def histogramstretching(img):
    newimg= img.copy()
    Imin = np.min(img)  
    Imax = np.max(img)

    newimg = ((img - Imin) / (Imax - Imin) * 255).astype(np.uint8)
    return newimg

def histogrameqlization(img):
    newimg = img.copy()
    histo,bin = np.histogram(newimg,bins=256,range=(0,255))
    totalpixel = np.sum(histo)
    pmf = []
    for i in histo:
        pmf.append(i/totalpixel)
    
    cdf = []
    Sum = 0
    for i in range(256):
        Sum = Sum + pmf[i]
        cdf.append(Sum*255)
    cdf = np.array(cdf) 
    newimg = cdf[newimg].astype(np.uint8)
    return newimg
def showimg(img, fun):
    if fun == 1:
        cimg = histogramstretching(img)
        title1 = "histogram stretched image"
        funcname = "Histogram Stretching"

    elif fun == 2:
        cimg = histogrameqlization(img)
        title1 = "histogram equalized image"
        funcname = "Histogram Equalization"

    else:
        print("invalid command")
        return


    fig, ax = plt.subplots(2, 2, figsize=(10, 10))
    fig.suptitle(funcname, fontsize=16)

    ax[0][0].imshow(img, cmap='gray')
    ax[0][0].set_title("Original Image")
    ax[0][1].hist(img.ravel(), bins=256, range=(0, 255), color='gray')
    ax[0][1].set_title("Original Histogram")

    ax[1][0].imshow(cimg, cmap='gray')
    ax[1][0].set_title(title1)
    ax[1][1].hist(cimg.ravel(), bins=256, range=(0, 255), color='gray')
    ax[1][1].set_title("New Histogram")

    plt.tight_layout()
    plt.show()
    plt.close()
 


if __name__ == "__main__":
   
   path = input("Enter image path: ")
img = skio.imread(path,as_gray =True)

func = int(input("Enter 1 for histogram stretching \nEnter 2 for histogram equalization :\n "))
showimg(img, func)
if __name__ == "__main__":
    main()