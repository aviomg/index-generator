import os
import sys
targetdir=r"brain"
targetdirreal=r"/Users/avikumar/Desktop/avi's brain"
#for root,dirs,files in os.walk(targetdir):
#    for fname in files:
#        print(f"fname is {fname}")
#    for d in dirs:
#        print(f"dir name is {d}")
 
testdir=r"brain/coding stuff"

def create_index(folderpath):
    print(f"creating index for {folderpath}")
    indexname="~" + os.path.basename(folderpath) + ".md"
    fullpath=os.path.join(folderpath,indexname)
    cont  = os.listdir(folderpath)
    added=[]
    with open(fullpath,'w') as f:
        for item in cont:
            itempath=os.path.join(folderpath,item)
            if os.path.isfile(itempath):
                if item != indexname:
                    linetoadd="[[" + item + "]]"
                    f.write(linetoadd)
                    f.write("\n")
                    added.append(item)
            elif os.path.isdir(itempath):
                subfolderindex = "~" + item + ".md"
                linetoadd="[[" + subfolderindex + "]]"
                f.write(linetoadd)
                f.write("\n")
                added.append(subfolderindex)
            else:
                print(f"item which is not file or folder found in {folderpath}: {item}")
    print(f"items added to index: ")
    for i in cont:
        print(f"\t\t\t{i}")
    print("\n")
        #for root,dirs,files in os.walk(folderpath):
        #    for fname in files:
        #        if fname != indexname:
        #            linetoadd="[[" + fname + "]]"
        #            f.write(linetoadd)
        #            f.write("\n")
        #    for d in dirs:
                #here i will first do recursive call
               # fullpath=os.path.join(folderpath,d)
               # create_index(fullpath)
        #        linetoadd="[[" + d + "]]"
        #        f.write(linetoadd)
        #        f.write("\n")
        #f.write("my new file")     


def main(root_path):
    for root,dirs,files in os.walk(root_path):
        for d in dirs:
            dpath=os.path.join(root,d)
            create_index(dpath)


if __name__ == "__main__":
    if len(sys.argv)<2:
        print(f"A folder path was not provided")
    else:
        root = sys.argv[1]
        if not os.path.isdir(root):
            print(f"The provided path does not exist.")
        else:
            print(f"Generating Index files for folders in {root}")
            print("\n")
            main(root)
        
        

'''
1. walk through every file in the root. we only care about folders
2. for each folder, call a function that:
        - creates the index file, inside of that folder
        - walks every file, subfolder in that folder
        - for each, add a backlink to the index
        - for folders, recurse/enter a function to do the same process on that folder
        - when this recursive call returns, THEN add that folder name as a backlink on the curr folder

'''