package com.service;

import com.baomidou.mybatisplus.mapper.Wrapper;
import com.baomidou.mybatisplus.service.IService;
import com.utils.PageUtils;
import com.entity.DiscussyonghugonglveEntity;
import java.util.List;
import java.util.Map;
import com.entity.vo.DiscussyonghugonglveVO;
import org.apache.ibatis.annotations.Param;
import com.entity.view.DiscussyonghugonglveView;


/**
 * 用户攻略评论表
 *
 * @author 
 * @email 
 * @date 2030-02-11 16:46:56
 */
public interface DiscussyonghugonglveService extends IService<DiscussyonghugonglveEntity> {

    PageUtils queryPage(Map<String, Object> params);
    
   	List<DiscussyonghugonglveVO> selectListVO(Wrapper<DiscussyonghugonglveEntity> wrapper);
   	
   	DiscussyonghugonglveVO selectVO(@Param("ew") Wrapper<DiscussyonghugonglveEntity> wrapper);
   	
   	List<DiscussyonghugonglveView> selectListView(Wrapper<DiscussyonghugonglveEntity> wrapper);
   	
   	DiscussyonghugonglveView selectView(@Param("ew") Wrapper<DiscussyonghugonglveEntity> wrapper);
   	
   	PageUtils queryPage(Map<String, Object> params,Wrapper<DiscussyonghugonglveEntity> wrapper);
   	

}

