package com.service;

import com.baomidou.mybatisplus.mapper.Wrapper;
import com.baomidou.mybatisplus.service.IService;
import com.utils.PageUtils;
import com.entity.LvyouyoujiEntity;
import java.util.List;
import java.util.Map;
import com.entity.vo.LvyouyoujiVO;
import org.apache.ibatis.annotations.Param;
import com.entity.view.LvyouyoujiView;


/**
 * 旅游游记
 *
 * @author 
 * @email 
 * @date 2030-02-11 16:46:55
 */
public interface LvyouyoujiService extends IService<LvyouyoujiEntity> {

    PageUtils queryPage(Map<String, Object> params);
    
   	List<LvyouyoujiVO> selectListVO(Wrapper<LvyouyoujiEntity> wrapper);
   	
   	LvyouyoujiVO selectVO(@Param("ew") Wrapper<LvyouyoujiEntity> wrapper);
   	
   	List<LvyouyoujiView> selectListView(Wrapper<LvyouyoujiEntity> wrapper);
   	
   	LvyouyoujiView selectView(@Param("ew") Wrapper<LvyouyoujiEntity> wrapper);
   	
   	PageUtils queryPage(Map<String, Object> params,Wrapper<LvyouyoujiEntity> wrapper);
   	

}

