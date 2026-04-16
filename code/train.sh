NPROC_PER_NODE=1 \
CUDA_VISIBLE_DEVICES=0 \
swift sft \
    --model /mnt/pfs/jh/Users/wangshenyang/working_paper/NL2TL/model/Qwen/Qwen3-1.7B \
    --train_type full \
    --dataset '/mnt/pfs/jh/Users/wangshenyang/working_paper/data/data_train_nothink/train.jsonl' \
    --load_from_cache_file true \
    --split_dataset_ratio 0.01 \
    --torch_dtype bfloat16 \
    --num_train_epochs 3 \
    --per_device_train_batch_size 64 \
    --per_device_eval_batch_size 64 \
    --learning_rate 1e-5 \
    --gradient_accumulation_steps 1 \
    --packing false \
    --eval_steps 100 \
    --save_steps 100 \
    --logging_steps 5 \
    --max_length 512 \
    --warmup_ratio 0.05 \
    --dataloader_num_workers 8 \
    --dataset_num_proc 8 \
    --save_total_limit 2 \
    --save_only_model true \
    --output_dir /mnt/pfs/jh/Users/wangshenyang/working_paper/trained_models \
    --deepspeed zero3 \
    --use_liger_kernel true \
    --attn_impl flash_attn \
    --report_to swanlab \
    --swanlab_project NL2TL_project