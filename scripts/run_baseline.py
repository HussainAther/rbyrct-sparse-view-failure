import numpy as np
from pathlib import Path
from rbyrct_common import save_json
def main():
    out=[]
    for budget in [4,8,16,32,64]:
        for missing_deg in [0,30,60,90,120]:
            artifact_proxy=(1/budget)*(1+missing_deg/90)
            false_positive_proxy=min(1.0,0.05+2.5*artifact_proxy)
            out.append({"ray_budget":budget,"missing_angle_deg":missing_deg,"artifact_proxy":artifact_proxy,"false_positive_proxy":false_positive_proxy})
    save_json(Path("outputs")/"failure_map.json",out); print({"cases":len(out)})
if __name__=="__main__": main()
