package com.service;

import com.baomidou.mybatisplus.mapper.Wrapper;
import com.baomidou.mybatisplus.service.IService;
import com.utils.PageUtils;
import com.entity.YonghugonglveEntity;
import java.util.List;
import java.util.Map;
import com.entity.vo.YonghugonglveVO;
import org.apache.ibatis.annotations.Param;
import com.entity.view.YonghugonglveView;


/**
 * 用户攻略
 *
 * @author 
 * @email 
 * @date 2030-02-11 16:46:55
 */
public interface YonghugonglveService extends IService<YonghugonglveEntity> {

    PageUtils queryPage(Map<String, Object> params);
    
   	List<YonghugonglveVO> selectListVO(Wrapper<YonghugonglveEntity> wrapper);
   	
   	YonghugonglveVO selectVO(@Param("ew") Wrapper<YonghugonglveEntity> wrapper);
   	
   	List<YonghugonglveView> selectListView(Wrapper<YonghugonglveEntity> wrapper);
   	
   	YonghugonglveView selectView(@Param("ew") Wrapper<YonghugonglveEntity> wrapper);
   	
   	PageUtils queryPage(Map<String, Object> params,Wrapper<YonghugonglveEntity> wrapper);
   	

}

