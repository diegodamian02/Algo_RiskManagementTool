import java.util.*;
public class DiegoIterator implements Iterator<Integer>{

    private List<List<Integer>> nestedList;
    private int outerIdx;
    private int innerIdx;

    public DiegoIterator(List<List<Integer>> nestedList){
        this.nestedList = nestedList;
        outerIdx = 0;
        innerIdx = 0;
    }

    private void advanceToNext() {
        while(outerIdx < nestedList.size() && (nestedList.get(outerIdx) == null|| innerIdx >= nestedList.get(outerIdx).size())) {
            outerIdx++;
            innerIdx = 0;
        }
    }

    @Override
    public boolean hasNext() {
        return outerIdx < nestedList.size();
    }

    @Override
    public Integer next() {
        if (!hasNext()) throw new NoSuchElementException();

        int result = nestedList.get(outerIdx).get(innerIdx++);
        advanceToNext();
        return result;
    }
}
