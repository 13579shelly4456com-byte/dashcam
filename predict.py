from xml.parsers.expat import model

from ultralytics import YOLO

def main():
    
    model = YOLO("runs/detect/stage4-v3/weights/best.pt")

    # 2. 對 test 資料夾裡面的圖片進行預測
    # save=True 會把框好物件的照片自動存到 runs/detect/predict 資料夾中
    #results = model(source="dataset/test/images", save=True) 
    #results = model.predict(
    #    source="dataset/test/images",
    #    conf=0.4,
    #    iou=0.5,
    #    save=True,
#)
    results = model.predict(
        source="000834.mp4",
        conf=0.4,
        save=True,
        stream=True
    )

    # 因為開啟了 stream=True，必須用迴圈把結果跑完才會寫入檔案
    for r in results:
        pass

    print("測試完成！結果已經儲存至 runs/detect/predict 底下！")

if __name__ == '__main__':
    main()