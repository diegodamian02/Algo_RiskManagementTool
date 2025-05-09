import java.util.*;
public class whoops implements Iterator<Integer> {

    private List<Integer> list;
    private int idx = 0;

    public whoops (List<Integer> list){
        this.list = list;
    }

    @Override
    public boolean hasNext(){
        return idx < list.size();
    }

    @Override
    public Integer next(){
        if (this.hasNext()) {
            return list.get(idx++);
        }
        else{
            throw new NoSuchElementException();
        }
    }
}
