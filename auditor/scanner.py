import time,os, logging, traceback, shutil
from config import (
    SOURCE_DIR,
    TARGET_DIR,
    LOG_DIR,
    EXTENSIONS,
    DAYS_THRESHOLD,
    SECONDS_IN_A_DAY,
    DRY_RUN,
)

log_file= os.path.join(LOG_DIR, "audit_log_scan.txt")

os.makedirs(TARGET_DIR, exist_ok=True)
os.makedirs(LOG_DIR, exist_ok=True)


# setting up the scanning format
logging.basicConfig(
    filename=log_file,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)
#exception errors
def log_exception(e):
    logging.error(f"Exception occurred: {e}")
    logging.error(traceback.format_exc())

def scan_files(
    override_days=None,
    override_extensions=None,
    dry_run_override=None,
    verbose=False
):
    result=[]
    is_dry_run = dry_run_override if dry_run_override is not None else DRY_RUN
    try:
        now=time.time()

        for file in os.listdir(SOURCE_DIR):
            file_path = os.path.join(SOURCE_DIR, file)

            if not os.path.isfile(file_path):
                continue

            if os.path.splitext(file)[1].lower() not in EXTENSIONS:
                continue
            
            file_age = now - os.path.getmtime(file_path) #can be changed
            if file_age > DAYS_THRESHOLD * SECONDS_IN_A_DAY:
                if os.path.getsize(file_path)<=0:
                    logging.info(f"Skipping empty file: {file}")
                    continue
                file_size= os.path.getsize(file_path)

                if is_dry_run:
                    logging.info(f"[DRY RUN] Would move file: {file} (Age: {int(file_age/SECONDS_IN_A_DAY)} days)")
                #file moving to desired path

                else:

                    logging.info(f"Moving file:{file}")
                    shutil.move(file_path, TARGET_DIR)
                    if verbose:
                        print(f"Moved file: {file} (Age: {int(file_age/SECONDS_IN_A_DAY)} days, Size: {file_size} bytes)")

                result.append({
                                "file_name": file,
                                "original_path": file_path,
                                "new_path": os.path.join(TARGET_DIR, file),
                                "age_days": int(file_age / SECONDS_IN_A_DAY),
                                "size_bytes": file_size,
                                "extension": os.path.splitext(file)[1].lower()
                            })
        return result,is_dry_run
                        
    except Exception as e:
        log_exception(e)   

if __name__ == "__main__":
    scan_files()            