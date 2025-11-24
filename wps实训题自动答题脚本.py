import os
import shutil
import glob

def copy_reference_to_answer():
    """
    将参考答案文件夹中的所有文件复制到对应的作答文件夹中
    """
    # 获取 wpsexam/wpaexam 根目录（位于 当前用户文档 文件夹）
    docs_dir = os.path.join(os.path.expanduser("~"), "Documents")
    base_dir_candidates = [
        os.path.join(docs_dir, "wpsexam"),
        os.path.join(docs_dir, "wpaexam"),
    ]
    base_dir = next((p for p in base_dir_candidates if os.path.isdir(p)), base_dir_candidates[0])

    # 定义参考答案和作答文件的根目录
    reference_dir = os.path.join(base_dir, "wps000000001_参考答案")
    answer_dir = os.path.join(base_dir, "wps000000001_作答文件")
    
    # 检查目录是否存在
    if not os.path.exists(reference_dir):
        print(f"参考答案目录不存在: {reference_dir}")
        return
    
    if not os.path.exists(answer_dir):
        print(f"作答文件目录不存在: {answer_dir}")
        return
    
    # 获取所有参考答案题目文件夹
    reference_folders = glob.glob(os.path.join(reference_dir, "参考答案_题目*"))
    
    print(f"找到 {len(reference_folders)} 个参考答案题目文件夹")
    
    for ref_folder in reference_folders:
        # 提取题目编号
        folder_name = os.path.basename(ref_folder)
        topic_num = folder_name.replace("参考答案_题目", "")
        
        # 构建对应的作答文件夹路径
        answer_folder = os.path.join(answer_dir, f"作答文件_题目{topic_num}")
        
        if not os.path.exists(answer_folder):
            print(f"作答文件夹不存在: {answer_folder}")
            continue
        
        print(f"正在处理题目{topic_num}...")
        
        # 获取参考答案文件夹中的所有文件
        for root, dirs, files in os.walk(ref_folder):
            for file in files:
                # 跳过临时文件
                if file.startswith("~$"):
                    continue
                
                src_file = os.path.join(root, file)
                
                # 计算相对路径
                rel_path = os.path.relpath(src_file, ref_folder)
                dst_file = os.path.join(answer_folder, rel_path)
                
                # 创建目标目录（如果不存在）
                dst_dir = os.path.dirname(dst_file)
                if not os.path.exists(dst_dir):
                    os.makedirs(dst_dir)
                
                try:
                    # 复制文件
                    shutil.copy2(src_file, dst_file)
                    print(f"  复制: {file} -> {dst_file}")
                except Exception as e:
                    print(f"  复制失败: {file} - {str(e)}")
    
    print("所有文件复制完成！")

if __name__ == "__main__":
    copy_reference_to_answer()